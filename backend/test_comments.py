import pytest
import json
from app import app, db, Task, Comment


@pytest.fixture
def client():
    # use in-memory db for testing
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.drop_all()


@pytest.fixture
def sample_task(client):
    # need a task to attach comments to
    task = Task(title='Test Task', description='Test Description', status='pending')
    db.session.add(task)
    db.session.commit()
    return task


@pytest.fixture
def sample_comment(client, sample_task):
    comment = Comment(
        content='Test Comment',
        author='Test Author',
        task_id=sample_task.id
    )
    db.session.add(comment)
    db.session.commit()
    return comment


class TestCommentAPI:
    
    def test_create_comment_success(self, client, sample_task):
        response = client.post(
            f'/api/tasks/{sample_task.id}/comments',
            data=json.dumps({
                'content': 'New comment content',
                'author': 'John Doe'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['content'] == 'New comment content'
        assert data['author'] == 'John Doe'
        assert data['task_id'] == sample_task.id
        assert 'id' in data
        assert 'created_at' in data
    
    def test_create_comment_missing_content(self, client, sample_task):
        """Test creating a comment without content"""
        response = client.post(
            f'/api/tasks/{sample_task.id}/comments',
            data=json.dumps({
                'author': 'John Doe'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_comment_missing_author(self, client, sample_task):
        """Test creating a comment without author"""
        response = client.post(
            f'/api/tasks/{sample_task.id}/comments',
            data=json.dumps({
                'content': 'Test content'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_create_comment_invalid_task(self, client):
        """Test creating a comment for non-existent task"""
        response = client.post(
            '/api/tasks/9999/comments',
            data=json.dumps({
                'content': 'Test content',
                'author': 'John Doe'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 404
    
    def test_get_all_comments_for_task(self, client, sample_task):
        """Test retrieving all comments for a task"""
        # Create multiple comments
        comment1 = Comment(content='Comment 1', author='Author 1', task_id=sample_task.id)
        comment2 = Comment(content='Comment 2', author='Author 2', task_id=sample_task.id)
        db.session.add_all([comment1, comment2])
        db.session.commit()
        
        response = client.get(f'/api/tasks/{sample_task.id}/comments')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data) == 2
        assert data[0]['content'] == 'Comment 1'
        assert data[1]['content'] == 'Comment 2'
    
    def test_get_comments_empty_list(self, client, sample_task):
        """Test retrieving comments when none exist"""
        response = client.get(f'/api/tasks/{sample_task.id}/comments')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data) == 0
        assert isinstance(data, list)
    
    def test_get_single_comment(self, client, sample_comment):
        """Test retrieving a single comment by ID"""
        response = client.get(f'/api/comments/{sample_comment.id}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['id'] == sample_comment.id
        assert data['content'] == sample_comment.content
        assert data['author'] == sample_comment.author
    
    def test_get_single_comment_not_found(self, client):
        """Test retrieving a non-existent comment"""
        response = client.get('/api/comments/9999')
        
        assert response.status_code == 404
    
    def test_update_comment_success(self, client, sample_comment):
        """Test updating a comment successfully"""
        response = client.put(
            f'/api/comments/{sample_comment.id}',
            data=json.dumps({
                'content': 'Updated content',
                'author': 'Updated Author'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['content'] == 'Updated content'
        assert data['author'] == 'Updated Author'
        assert data['id'] == sample_comment.id
    
    def test_update_comment_partial(self, client, sample_comment):
        """Test updating only content of a comment"""
        original_author = sample_comment.author
        
        response = client.put(
            f'/api/comments/{sample_comment.id}',
            data=json.dumps({
                'content': 'Only content updated'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['content'] == 'Only content updated'
        assert data['author'] == original_author
    
    def test_update_comment_not_found(self, client):
        """Test updating a non-existent comment"""
        response = client.put(
            '/api/comments/9999',
            data=json.dumps({
                'content': 'Updated content'
            }),
            content_type='application/json'
        )
        
        assert response.status_code == 404
    
    def test_update_comment_no_data(self, client, sample_comment):
        """Test updating a comment with no data"""
        response = client.put(
            f'/api/comments/{sample_comment.id}',
            data=json.dumps({}),
            content_type='application/json'
        )
        
        assert response.status_code == 400
    
    def test_delete_comment_success(self, client, sample_comment):
        """Test deleting a comment successfully"""
        comment_id = sample_comment.id
        
        response = client.delete(f'/api/comments/{comment_id}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'message' in data
        
        # Verify comment is deleted
        get_response = client.get(f'/api/comments/{comment_id}')
        assert get_response.status_code == 404
    
    def test_delete_comment_not_found(self, client):
        """Test deleting a non-existent comment"""
        response = client.delete('/api/comments/9999')
        
        assert response.status_code == 404
    
    def test_cascade_delete_comments_with_task(self, client, sample_task):
        """Test that comments are deleted when task is deleted"""
        # Create comments for the task
        comment1 = Comment(content='Comment 1', author='Author 1', task_id=sample_task.id)
        comment2 = Comment(content='Comment 2', author='Author 2', task_id=sample_task.id)
        db.session.add_all([comment1, comment2])
        db.session.commit()
        
        comment1_id = comment1.id
        comment2_id = comment2.id
        
        # Delete the task
        client.delete(f'/api/tasks/{sample_task.id}')
        
        # Verify comments are also deleted
        assert client.get(f'/api/comments/{comment1_id}').status_code == 404
        assert client.get(f'/api/comments/{comment2_id}').status_code == 404
    
    def test_comment_timestamps(self, client, sample_comment):
        """Test that created_at and updated_at timestamps are set"""
        response = client.get(f'/api/comments/{sample_comment.id}')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert 'created_at' in data
        assert 'updated_at' in data
        assert data['created_at'] is not None
        assert data['updated_at'] is not None

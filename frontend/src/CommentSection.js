import React, { useState, useEffect } from 'react';
import { getComments, createComment, updateComment, deleteComment } from './api';

const CommentSection = ({ taskId }) => {
  const [comments, setComments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [newComment, setNewComment] = useState({ content: '', author: '' });
  const [editingComment, setEditingComment] = useState(null);

  const fetchComments = async () => {
    try {
      setLoading(true);
      const data = await getComments(taskId);
      setComments(data);
      setError(null);
    } catch (err) {
      setError('Failed to load comments');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchComments();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [taskId]);

  const handleCreateComment = async (e) => {
    e.preventDefault();
    
    // make sure they filled out both fields
    if (!newComment.content.trim() || !newComment.author.trim()) {
      setError('Content and author are required');
      return;
    }

    try {
      await createComment(taskId, newComment);
      setNewComment({ content: '', author: '' });  // clear form
      fetchComments();
      setError(null);
    } catch (err) {
      setError('Failed to create comment');
      console.error(err);
    }
  };

  const handleUpdateComment = async (commentId, updatedData) => {
    try {
      await updateComment(commentId, updatedData);
      setEditingComment(null);
      fetchComments();
      setError(null);
    } catch (err) {
      setError('Failed to update comment');
      console.error(err);
    }
  };

  const handleDeleteComment = async (commentId) => {
    // double check before deleting
    if (!window.confirm('Are you sure you want to delete this comment?')) {
      return;
    }

    try {
      await deleteComment(commentId);
      fetchComments();
      setError(null);
    } catch (err) {
      setError('Failed to delete comment');
      console.error(err);
    }
  };

  const startEdit = (comment) => {
    setEditingComment({
      id: comment.id,
      content: comment.content,
      author: comment.author
    });
  };

  const cancelEdit = () => {
    setEditingComment(null);
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
  };

  if (loading) {
    return <div className="loading">Loading comments...</div>;
  }

  return (
    <div className="comments-section">
      <h4>Comments ({comments.length})</h4>

      {error && <div className="error-message">{error}</div>}

      <form className="comment-form" onSubmit={handleCreateComment}>
        <div className="form-group">
          <label htmlFor="author">Your Name *</label>
          <input
            type="text"
            id="author"
            value={newComment.author}
            onChange={(e) => setNewComment({ ...newComment, author: e.target.value })}
            placeholder="Enter your name"
            required
          />
        </div>
        <div className="form-group">
          <label htmlFor="content">Comment *</label>
          <textarea
            id="content"
            value={newComment.content}
            onChange={(e) => setNewComment({ ...newComment, content: e.target.value })}
            placeholder="Write a comment..."
            required
          />
        </div>
        <button type="submit" className="btn btn-success">Add Comment</button>
      </form>

      <div className="comment-list">
        {comments.length === 0 ? (
          <div className="empty-state">No comments yet. Be the first to comment!</div>
        ) : (
          comments.map((comment) => (
            <div key={comment.id} className="comment-card">
              {editingComment && editingComment.id === comment.id ? (
                <form
                  onSubmit={(e) => {
                    e.preventDefault();
                    handleUpdateComment(comment.id, {
                      content: editingComment.content,
                      author: editingComment.author
                    });
                  }}
                >
                  <div className="form-group">
                    <label>Author</label>
                    <input
                      type="text"
                      value={editingComment.author}
                      onChange={(e) => setEditingComment({ ...editingComment, author: e.target.value })}
                      required
                    />
                  </div>
                  <div className="form-group">
                    <label>Comment</label>
                    <textarea
                      value={editingComment.content}
                      onChange={(e) => setEditingComment({ ...editingComment, content: e.target.value })}
                      required
                    />
                  </div>
                  <div className="btn-group">
                    <button type="submit" className="btn btn-success">Save</button>
                    <button type="button" className="btn btn-secondary" onClick={cancelEdit}>
                      Cancel
                    </button>
                  </div>
                </form>
              ) : (
                <>
                  <div className="comment-header">
                    <span className="comment-author">{comment.author}</span>
                    <span className="comment-date">{formatDate(comment.created_at)}</span>
                  </div>
                  <div className="comment-content">{comment.content}</div>
                  <div className="comment-actions">
                    <button
                      className="btn btn-secondary"
                      onClick={() => startEdit(comment)}
                    >
                      Edit
                    </button>
                    <button
                      className="btn btn-danger"
                      onClick={() => handleDeleteComment(comment.id)}
                    >
                      Delete
                    </button>
                  </div>
                </>
              )}
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default CommentSection;

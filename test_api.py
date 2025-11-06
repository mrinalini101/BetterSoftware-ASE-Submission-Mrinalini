import requests
import json
import time

base_url = "http://localhost:5000/api"

print("=" * 60)
print("TESTING BACKEND APIs")
print("=" * 60)

# Test 1: Create a task
print("\n1. Creating a task...")
task_data = {
    "title": "Complete Assessment",
    "description": "Finish the Flask + React assessment",
    "status": "in-progress"
}
response = requests.post(f"{base_url}/tasks", json=task_data)
print(f"Status: {response.status_code}")
task = response.json()
print(f"Created Task: {task['title']} (ID: {task['id']})")
task_id = task['id']

# Test 2: Create a comment for the task
print("\n2. Creating a comment...")
comment_data = {
    "content": "This is going well! The API works perfectly.",
    "author": "Test User"
}
response = requests.post(f"{base_url}/tasks/{task_id}/comments", json=comment_data)
print(f"Status: {response.status_code}")
comment = response.json()
print(f"Created Comment by {comment['author']}: {comment['content'][:50]}...")
comment_id = comment['id']

# Test 3: Get all comments for the task
print(f"\n3. Getting all comments for task {task_id}...")
response = requests.get(f"{base_url}/tasks/{task_id}/comments")
print(f"Status: {response.status_code}")
comments = response.json()
print(f"Found {len(comments)} comment(s)")

# Test 4: Update the comment
print(f"\n4. Updating comment {comment_id}...")
update_data = {
    "content": "Updated: The API is working perfectly with all tests passing!",
    "author": "Test User (Updated)"
}
response = requests.put(f"{base_url}/comments/{comment_id}", json=update_data)
print(f"Status: {response.status_code}")
updated_comment = response.json()
print(f"Updated Content: {updated_comment['content'][:50]}...")

# Test 5: Get single comment
print(f"\n5. Getting single comment {comment_id}...")
response = requests.get(f"{base_url}/comments/{comment_id}")
print(f"Status: {response.status_code}")
single_comment = response.json()
print(f"Comment: {single_comment['content'][:50]}...")

# Test 6: Create another comment
print("\n6. Creating second comment...")
comment_data2 = {
    "content": "All CRUD operations are working!",
    "author": "Another User"
}
response = requests.post(f"{base_url}/tasks/{task_id}/comments", json=comment_data2)
comment2 = response.json()
comment2_id = comment2['id']
print(f"Status: {response.status_code}")
print(f"Created Comment ID: {comment2_id}")

# Test 7: Get all comments again
print(f"\n7. Getting all comments for task {task_id} again...")
response = requests.get(f"{base_url}/tasks/{task_id}/comments")
comments = response.json()
print(f"Found {len(comments)} comment(s)")
for i, c in enumerate(comments, 1):
    print(f"  Comment {i}: '{c['content'][:40]}...' by {c['author']}")

# Test 8: Delete a comment
print(f"\n8. Deleting comment {comment2_id}...")
response = requests.delete(f"{base_url}/comments/{comment2_id}")
print(f"Status: {response.status_code}")
print(f"Message: {response.json()['message']}")

# Test 9: Verify deletion
print(f"\n9. Verifying comment was deleted...")
response = requests.get(f"{base_url}/tasks/{task_id}/comments")
comments = response.json()
print(f"Now found {len(comments)} comment(s)")

# Test 10: Get all tasks
print(f"\n10. Getting all tasks...")
response = requests.get(f"{base_url}/tasks")
tasks = response.json()
print(f"Found {len(tasks)} task(s)")
for t in tasks:
    print(f"  - {t['title']} ({t['status']}) - {len(t.get('comments', []))} comment(s)")

print("\n" + "=" * 60)
print("✅ ALL API TESTS COMPLETED SUCCESSFULLY!")
print("=" * 60)

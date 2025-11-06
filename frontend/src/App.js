import React, { useState, useEffect } from 'react';
import TaskForm from './TaskForm';
import CommentSection from './CommentSection';
import { getTasks, createTask, updateTask, deleteTask } from './api';
import './index.css';

function App() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [editingTask, setEditingTask] = useState(null);

  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const data = await getTasks();
      setTasks(data);
      setError(null);
    } catch (err) {
      setError('Failed to load tasks. Make sure the backend is running on http://localhost:5000');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateTask = async (taskData) => {
    try {
      await createTask(taskData);
      fetchTasks();  // refresh the list
      setError(null);
    } catch (err) {
      setError('Failed to create task');
      console.error(err);
    }
  };

  const handleUpdateTask = async (taskData) => {
    try {
      await updateTask(editingTask.id, taskData);
      setEditingTask(null);
      fetchTasks();
      setError(null);
    } catch (err) {
      setError('Failed to update task');
      console.error(err);
    }
  };

  const handleDeleteTask = async (taskId) => {
    if (!window.confirm('Are you sure you want to delete this task? All comments will also be deleted.')) {
      return;
    }

    try {
      await deleteTask(taskId);
      fetchTasks();
      setError(null);
    } catch (err) {
      setError('Failed to delete task');
      console.error(err);
    }
  };

  const startEdit = (task) => {
    setEditingTask(task);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const cancelEdit = () => {
    setEditingTask(null);
  };

  if (loading) {
    return (
      <div className="app">
        <div className="loading">Loading tasks...</div>
      </div>
    );
  }

  return (
    <div className="app">
      <h1>Task Management</h1>

      {error && <div className="error-message">{error}</div>}

      {editingTask ? (
        <TaskForm
          onSubmit={handleUpdateTask}
          initialData={editingTask}
          onCancel={cancelEdit}
        />
      ) : (
        <TaskForm onSubmit={handleCreateTask} />
      )}

      <div className="task-list">
        {tasks.length === 0 ? (
          <div className="empty-state">
            <p>No tasks yet. Create your first task above!</p>
          </div>
        ) : (
          tasks.map((task) => (
            <div key={task.id} className="task-card">
              <div className="task-header">
                <div>
                  <h3 className="task-title">{task.title}</h3>
                  <span className={`task-status ${task.status}`}>
                    {task.status}
                  </span>
                </div>
              </div>

              {task.description && (
                <p className="task-description">{task.description}</p>
              )}

              <div className="task-actions">
                <button
                  className="btn btn-primary"
                  onClick={() => startEdit(task)}
                >
                  Edit Task
                </button>
                <button
                  className="btn btn-danger"
                  onClick={() => handleDeleteTask(task.id)}
                >
                  Delete Task
                </button>
              </div>

              <CommentSection taskId={task.id} />
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default App;

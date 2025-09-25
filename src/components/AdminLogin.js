import React, { useState } from 'react';
import { Modal, Form, Button, Alert, Card } from 'react-bootstrap';

const AdminLogin = ({ show, onClose, onLogin }) => {
  const [credentials, setCredentials] = useState({ username: '', password: '' });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleLogin = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:5000/api/admin/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(credentials)
      });

      const result = await response.json();
      
      if (result.success) {
        localStorage.setItem('adminSession', result.session_token);
        localStorage.setItem('userTier', result.tier);
        onLogin(result.tier);
        onClose();
      } else {
        setError(result.error || 'Login failed');
      }
    } catch (error) {
      setError('Connection error. Please try again.');
    }
    
    setLoading(false);
  };

  return (
    <Modal show={show} onHide={onClose} centered>
      <Modal.Header closeButton className="angel-card">
        <Modal.Title>🛡️ ANGELSUCCESS Admin Login</Modal.Title>
      </Modal.Header>
      <Modal.Body className="angel-card">
        <Card.Body>
          {error && <Alert variant="danger">{error}</Alert>}
          <Form onSubmit={handleLogin}>
            <Form.Group className="mb-3">
              <Form.Label>Username</Form.Label>
              <Form.Control
                type="text"
                className="angel-form-control"
                value={credentials.username}
                onChange={(e) => setCredentials({...credentials, username: e.target.value})}
                required
              />
            </Form.Group>
            <Form.Group className="mb-4">
              <Form.Label>Password</Form.Label>
              <Form.Control
                type="password"
                className="angel-form-control"
                value={credentials.password}
                onChange={(e) => setCredentials({...credentials, password: e.target.value})}
                required
              />
            </Form.Group>
            <Button 
              type="submit" 
              className="btn-angel-primary w-100"
              disabled={loading}
            >
              {loading ? 'Logging in...' : 'Access Admin Dashboard'}
            </Button>
          </Form>
        </Card.Body>
      </Modal.Body>
    </Modal>
  );
};

export default AdminLogin;
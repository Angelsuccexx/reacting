import React, { useState } from 'react';
import { Navbar, Nav, Container, Button, Modal, Form } from 'react-bootstrap';
import { Link, useNavigate } from 'react-router-dom';

const Navigation = () => {
  const navigate = useNavigate();
  const [showAdminModal, setShowAdminModal] = useState(false);
  const [adminCredentials, setAdminCredentials] = useState({
    username: '',
    password: ''
  });

  const handleAdminLogin = (e) => {
    e.preventDefault();
    // Add your admin authentication logic here
    console.log('Admin login attempt:', adminCredentials);
    
    // For demo purposes, just close the modal
    setShowAdminModal(false);
    setAdminCredentials({ username: '', password: '' });
    
    // You can add actual authentication and redirect to admin panel
    // if (authenticated) {
    //   navigate('/admin');
    // }
  };

  return (
    <>
      <Navbar bg="dark" variant="dark" expand="lg" fixed="top">
        <Container>
          <Navbar.Brand as={Link} to="/" className="fw-bold fs-3">
            🛡️ ANGELSUCCESS
          </Navbar.Brand>
          
          <Navbar.Toggle aria-controls="basic-navbar-nav" />
          <Navbar.Collapse id="basic-navbar-nav">
            <Nav className="me-auto">
              <Nav.Link as={Link} to="/">Home</Nav.Link>
              <Nav.Link as={Link} to="/dashboard">Dashboard</Nav.Link>
              <Nav.Link href="#features">Features</Nav.Link>
              <Nav.Link href="#pricing">Pricing</Nav.Link>
              <Nav.Link href="#about">About</Nav.Link>
            </Nav>
            
            <Nav>
              <Button 
                variant="outline-light" 
                className="me-2"
                onClick={() => setShowAdminModal(true)}
              >
                Admin Login
              </Button>
              <Button 
                variant="warning" 
                onClick={() => navigate('/dashboard')}
              >
                Live Demo
              </Button>
            </Nav>
          </Navbar.Collapse>
        </Container>
      </Navbar>

      {/* Admin Login Modal */}
      <Modal show={showAdminModal} onHide={() => setShowAdminModal(false)}>
        <Modal.Header closeButton>
          <Modal.Title>Admin Login</Modal.Title>
        </Modal.Header>
        <Modal.Body>
          <Form onSubmit={handleAdminLogin}>
            <Form.Group className="mb-3">
              <Form.Label>Username</Form.Label>
              <Form.Control
                type="text"
                placeholder="Enter admin username"
                value={adminCredentials.username}
                onChange={(e) => setAdminCredentials({
                  ...adminCredentials,
                  username: e.target.value
                })}
                required
              />
            </Form.Group>
            <Form.Group className="mb-3">
              <Form.Label>Password</Form.Label>
              <Form.Control
                type="password"
                placeholder="Enter admin password"
                value={adminCredentials.password}
                onChange={(e) => setAdminCredentials({
                  ...adminCredentials,
                  password: e.target.value
                })}
                required
              />
            </Form.Group>
            <div className="d-grid gap-2">
              <Button variant="primary" type="submit">
                Login
              </Button>
            </div>
          </Form>
        </Modal.Body>
      </Modal>
    </>
  );
};

export default Navigation;
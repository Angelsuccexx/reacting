import React, { useState } from 'react';
import { Card, Button, Form, Table, Badge, Modal } from 'react-bootstrap';

const SecurityControls = () => {
  const [blockedIPs, setBlockedIPs] = useState(['192.168.1.100', '10.0.0.5']);
  const [falsePositiveRate, setFalsePositiveRate] = useState(12.5);
  const [sensitivity, setSensitivity] = useState(75);

  const optimizeFalsePositives = () => {
    // Simulate AI optimization
    setFalsePositiveRate(prev => Math.max(2.5, prev - 10));
    setSensitivity(85);
  };

  const blockIP = (ip) => {
    if (!blockedIPs.includes(ip)) {
      setBlockedIPs([...blockedIPs, ip]);
    }
  };

  return (
    <div className="security-controls">
      <Row>
        <Col md={6}>
          <Card>
            <Card.Header>
              <h5>🛡️ Threat Blocking</h5>
            </Card.Header>
            <Card.Body>
              <p>Block malicious IP addresses automatically</p>
              <Table striped size="sm">
                <thead>
                  <tr>
                    <th>IP Address</th>
                    <th>Threat Level</th>
                    <th>Action</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td>192.168.1.100</td>
                    <td><Badge bg="danger">High</Badge></td>
                    <td><Button variant="outline-danger" size="sm">Unblock</Button></td>
                  </tr>
                  <tr>
                    <td>10.0.0.5</td>
                    <td><Badge bg="warning">Medium</Badge></td>
                    <td><Button variant="outline-danger" size="sm">Unblock</Button></td>
                  </tr>
                </tbody>
              </Table>
              <Form.Group>
                <Form.Label>Add IP to Blocklist</Form.Label>
                <div className="d-flex">
                  <Form.Control type="text" placeholder="e.g., 192.168.1.100" />
                  <Button variant="primary" className="ms-2">Block</Button>
                </div>
              </Form.Group>
            </Card.Body>
          </Card>
        </Col>

        <Col md={6}>
          <Card>
            <Card.Header>
              <h5>⚡ AI Optimization</h5>
            </Card.Header>
            <Card.Body>
              <p>Reduce false positives with machine learning</p>
              
              <div className="mb-3">
                <strong>False Positive Rate: {falsePositiveRate}%</strong>
                <div className="progress">
                  <div 
                    className={`progress-bar ${falsePositiveRate > 20 ? 'bg-danger' : falsePositiveRate > 10 ? 'bg-warning' : 'bg-success'}`}
                    style={{ width: `${falsePositiveRate}%` }}
                  ></div>
                </div>
              </div>

              <div className="mb-3">
                <Form.Label>Detection Sensitivity: {sensitivity}%</Form.Label>
                <Form.Range 
                  min="1" 
                  max="100" 
                  value={sensitivity}
                  onChange={(e) => setSensitivity(e.target.value)}
                />
              </div>

              <Button variant="success" onClick={optimizeFalsePositives}>
                🧠 Optimize AI Models
              </Button>
              <small className="d-block mt-2 text-muted">
                ANGELSUCCESS Pro feature: Reduces false positives by up to 80%
              </small>
            </Card.Body>
          </Card>
        </Col>
      </Row>
    </div>
  );
};
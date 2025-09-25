import React, { useState } from 'react';
import { Modal, Form, Button, Alert, Row, Col } from 'react-bootstrap';

const PaymentModal = ({ show, onHide, plan }) => {
  const [paymentInfo, setPaymentInfo] = useState({
    cardNumber: '',
    expiry: '',
    cvv: '',
    name: ''
  });

  const handlePayment = () => {
    // Integrate with Stripe or PayPal
    alert(`Upgrading to ${plan} plan!`);
    onHide();
  };

  return (
    <Modal show={show} onHide={onHide} size="lg">
      <Modal.Header closeButton>
        <Modal.Title>Upgrade to ANGELSUCCESS {plan}</Modal.Title>
      </Modal.Header>
      <Modal.Body>
        <Alert variant="info">
          <strong>14-day free trial</strong> - Cancel anytime
        </Alert>

        <Form>
          <Form.Group className="mb-3">
            <Form.Label>Card Number</Form.Label>
            <Form.Control type="text" placeholder="1234 5678 9012 3456" />
          </Form.Group>

          <Row>
            <Col md={6}>
              <Form.Group className="mb-3">
                <Form.Label>Expiry Date</Form.Label>
                <Form.Control type="text" placeholder="MM/YY" />
              </Form.Group>
            </Col>
            <Col md={6}>
              <Form.Group className="mb-3">
                <Form.Label>CVV</Form.Label>
                <Form.Control type="text" placeholder="123" />
              </Form.Group>
            </Col>
          </Row>

          <Form.Group className="mb-3">
            <Form.Label>Cardholder Name</Form.Label>
            <Form.Control type="text" placeholder="John Doe" />
          </Form.Group>
        </Form>

        <div className="text-center">
          <h4>${plan === 'pro' ? '49' : '199'}/month</h4>
          <Button variant="success" size="lg" onClick={handlePayment}>
            Start Free Trial
          </Button>
        </div>
      </Modal.Body>
    </Modal>
  );
};
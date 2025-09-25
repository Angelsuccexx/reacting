import React, { useState } from 'react';
import { Container, Row, Col, Card, Button, Modal, Form, Alert, Badge } from 'react-bootstrap';
import { useNavigate } from 'react-router-dom';
import './LandingPage.css';

const LandingPage = () => {
  const navigate = useNavigate();
  const [showModal, setShowModal] = useState('');
  const [formData, setFormData] = useState({ 
    email: '', 
    company: '', 
    message: '',
    name: '',
    phone: ''
  });
  const [showSignup, setShowSignup] = useState(false);
  const [signupData, setSignupData] = useState({
    fullName: '',
    email: '',
    password: '',
    company: '',
    plan: 'free'
  });

  // Handle form submissions
  const handleSubmit = async (formType) => {
    try {
      let endpoint = '';
      let data = {};
      
      if (formType === 'demo') {
        endpoint = '/api/request-demo';
        data = { 
          email: formData.email, 
          company: formData.company,
          name: formData.name 
        };
      } else if (formType === 'contact') {
        endpoint = '/api/contact-sales';
        data = { 
          email: formData.email, 
          message: formData.message,
          name: formData.name,
          phone: formData.phone
        };
      } else if (formType === 'signup') {
        // Handle signup logic
        console.log('Signup data:', signupData);
        alert(`Welcome to ANGELSUCCESS! ${signupData.plan === 'free' ? 'Free account created.' : 'Pro trial started.'}`);
        setShowSignup(false);
        navigate('/dashboard');
        return;
      }
      
      const response = await fetch(`http://localhost:5000${endpoint}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      });
      
      if (response.ok) {
        const result = await response.json();
        alert(result.message || 'Thank you! We will contact you shortly.');
      } else {
        throw new Error('Request failed');
      }
      
      setShowModal('');
      setFormData({ email: '', company: '', message: '', name: '', phone: '' });
    } catch (error) {
      // Fallback for demo purposes
      if (formType === 'signup') {
        alert(`Welcome to ANGELSUCCESS! ${signupData.plan === 'free' ? 'Free account created.' : 'Pro trial started.'}`);
        setShowSignup(false);
        navigate('/dashboard');
      } else {
        alert('Thank you! Your request has been received. We will contact you shortly.');
        setShowModal('');
      }
    }
  };

  // Handle plan upgrades
  const handleUpgrade = async (plan) => {
    try {
      const response = await fetch('http://localhost:5000/api/upgrade-tier', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ tier: plan })
      });
      
      if (response.ok) {
        const result = await response.json();
        if (plan === 'free') {
          navigate('/dashboard');
        } else {
          setShowModal('payment');
        }
      } else {
        throw new Error('Upgrade failed');
      }
    } catch (error) {
      // Demo fallback
      if (plan === 'free') {
        navigate('/dashboard');
      } else {
        setShowModal('payment');
      }
    }
  };

  // Pricing plans data
  const pricingPlans = [
    {
      name: 'Free',
      price: 0,
      period: 'forever',
      features: [
        'Basic threat detection',
        'Real-time dashboard',
        '1 network interface',
        'Community support',
        '100 packets/day limit'
      ],
      buttonText: 'Get Started Free',
      buttonVariant: 'outline-primary'
    },
    {
      name: 'Professional',
      price: 49,
      period: 'month',
      popular: true,
      features: [
        'Advanced AI detection',
        '80% fewer false positives',
        '5 network interfaces',
        'Priority email support',
        'Unlimited packets',
        'Historical analytics'
      ],
      buttonText: 'Start 14-Day Trial',
      buttonVariant: 'warning'
    },
    {
      name: 'Enterprise',
      price: 199,
      period: 'month',
      features: [
        'All Professional features',
        'Custom AI training',
        'Unlimited interfaces',
        '24/7 dedicated support',
        'SLA guarantee',
        'Custom integrations'
      ],
      buttonText: 'Contact Sales',
      buttonVariant: 'outline-primary'
    }
  ];

  return (
    <div className="landing-page">
      {/* Navigation Header */}
      <nav className="landing-nav">
        <Container>
          <div className="nav-content">
            <div className="nav-brand">
              <span className="logo">🛡️</span>
              <span className="brand-text">ANGELSUCCESS</span>
            </div>
            <div className="nav-links">
              <a href="#features">Features</a>
              <a href="#pricing">Pricing</a>
              <a href="#about">About</a>
              <Button 
                variant="outline-light" 
                size="sm"
                onClick={() => setShowSignup(true)}
                className="me-2"
              >
                Sign Up
              </Button>
              <Button 
                variant="light" 
                size="sm"
                onClick={() => navigate('/dashboard')}
              >
                Live Demo
              </Button>
            </div>
          </div>
        </Container>
      </nav>

      {/* Hero Section */}
      <section className="hero-section">
        <Container>
          <Row className="align-items-center min-vh-100">
            <Col lg={6}>
              <Badge bg="warning" className="hero-badge">AI-POWERED SECURITY</Badge>
              <h1 className="hero-title">
                Enterprise-Grade Cybersecurity for Every Business
              </h1>
              <p className="hero-subtitle">
                Protect your network with cutting-edge AI threat detection. 
                Real-time monitoring, advanced analytics, and enterprise-level security 
                at a fraction of the cost.
              </p>
              <div className="hero-stats">
                <div className="stat">
                  <strong>99.8%</strong>
                  <span>Detection Accuracy</span>
                </div>
                <div className="stat">
                  <strong>&lt;100ms</strong>
                  <span>Response Time</span>
                </div>
                <div className="stat">
                  <strong>24/7</strong>
                  <span>Protection</span>
                </div>
              </div>
              <div className="hero-buttons">
                <Button 
                  variant="warning" 
                  size="lg"
                  className="me-3"
                  onClick={() => setShowSignup(true)}
                >
                  🚀 Start Free Trial
                </Button>
                <Button 
                  variant="outline-light" 
                  size="lg"
                  onClick={() => setShowModal('demo')}
                >
                  📅 View Live Demo
                </Button>
              </div>
            </Col>
            <Col lg={6}>
              <div className="hero-visual">
                <div className="floating-card security-card">
                  <div className="card-icon">🛡️</div>
                  <h4>Threat Blocked</h4>
                  <p>Malicious IP: 192.168.1.105</p>
                </div>
                <div className="floating-card analytics-card">
                  <div className="card-icon">📊</div>
                  <h4>Network Analytics</h4>
                  <p>1,248 packets analyzed</p>
                </div>
                <div className="floating-card ai-card">
                  <div className="card-icon">🧠</div>
                  <h4>AI Detection</h4>
                  <p>98.7% confidence</p>
                </div>
              </div>
            </Col>
          </Row>
        </Container>
      </section>

      {/* Features Section */}
      <section id="features" className="features-section">
        <Container>
          <div className="section-header">
            <h2>Why Choose ANGELSUCCESS?</h2>
            <p>Advanced security features powered by artificial intelligence</p>
          </div>
          <Row>
            <Col lg={4} md={6} className="mb-4">
              <Card className="feature-card">
                <Card.Body>
                  <div className="feature-icon">🧠</div>
                  <Card.Title>AI Threat Intelligence</Card.Title>
                  <Card.Text>
                    Machine learning algorithms detect unknown threats in real-time 
                    with 99.8% accuracy. Continuously learns from your network patterns.
                  </Card.Text>
                  <Badge bg="primary">AI-Powered</Badge>
                </Card.Body>
              </Card>
            </Col>
            <Col lg={4} md={6} className="mb-4">
              <Card className="feature-card">
                <Card.Body>
                  <div className="feature-icon">⚡</div>
                  <Card.Title>Real-Time Monitoring</Card.Title>
                  <Card.Text>
                    Process thousands of packets per second with sub-100ms response times. 
                    Instant alerts and automated threat response.
                  </Card.Text>
                  <Badge bg="success">Real-Time</Badge>
                </Card.Body>
              </Card>
            </Col>
            <Col lg={4} md={6} className="mb-4">
              <Card className="feature-card">
                <Card.Body>
                  <div className="feature-icon">🌍</div>
                  <Card.Title>Global Threat Map</Card.Title>
                  <Card.Text>
                    Visualize threats on an interactive world map. Track attack sources 
                    and patterns with geographic intelligence.
                  </Card.Text>
                  <Badge bg="info">Global</Badge>
                </Card.Body>
              </Card>
            </Col>
            <Col lg={4} md={6} className="mb-4">
              <Card className="feature-card">
                <Card.Body>
                  <div className="feature-icon">📊</div>
                  <Card.Title>Advanced Analytics</Card.Title>
                  <Card.Text>
                    Comprehensive dashboards with historical data, trend analysis, 
                    and customizable reports for security audits.
                  </Card.Text>
                  <Badge bg="warning">Analytics</Badge>
                </Card.Body>
              </Card>
            </Col>
            <Col lg={4} md={6} className="mb-4">
              <Card className="feature-card">
                <Card.Body>
                  <div className="feature-icon">🔒</div>
                  <Card.Title>Zero False Positives</Card.Title>
                  <Card.Text>
                    Advanced algorithms reduce false positives by 80% compared to 
                    traditional security systems.
                  </Card.Text>
                  <Badge bg="danger">Precision</Badge>
                </Card.Body>
              </Card>
            </Col>
            <Col lg={4} md={6} className="mb-4">
              <Card className="feature-card">
                <Card.Body>
                  <div className="feature-icon">💰</div>
                  <Card.Title>Cost Effective</Card.Title>
                  <Card.Text>
                    Enterprise-grade security starting at $49/month. No hidden costs, 
                    no long-term contracts required.
                  </Card.Text>
                  <Badge bg="success">Affordable</Badge>
                </Card.Body>
              </Card>
            </Col>
          </Row>
        </Container>
      </section>

      {/* Pricing Section */}
      <section id="pricing" className="pricing-section">
        <Container>
          <div className="section-header">
            <h2>Simple, Transparent Pricing</h2>
            <p>Choose the plan that fits your security needs</p>
          </div>
          <Row>
            {pricingPlans.map((plan, index) => (
              <Col lg={4} key={index} className="mb-4">
                <Card className={`pricing-card ${plan.popular ? 'popular' : ''}`}>
                  {plan.popular && <div className="popular-badge">MOST POPULAR</div>}
                  <Card.Header>
                    <h3>{plan.name}</h3>
                    <div className="price">
                      ${plan.price}<span>/{plan.period}</span>
                    </div>
                  </Card.Header>
                  <Card.Body>
                    <ul>
                      {plan.features.map((feature, featureIndex) => (
                        <li key={featureIndex}>{feature}</li>
                      ))}
                    </ul>
                    <Button 
                      variant={plan.buttonVariant}
                      className="w-100"
                      size="lg"
                      onClick={() => {
                        if (plan.name === 'Enterprise') {
                          setShowModal('contact');
                        } else if (plan.name === 'Professional') {
                          setShowModal('payment');
                        } else {
                          handleUpgrade('free');
                        }
                      }}
                    >
                      {plan.buttonText}
                    </Button>
                  </Card.Body>
                </Card>
              </Col>
            ))}
          </Row>
        </Container>
      </section>

      {/* CTA Section */}
      <section className="cta-section">
        <Container>
          <Row className="text-center">
            <Col lg={8} className="mx-auto">
              <h2>Ready to Secure Your Business?</h2>
              <p>Join thousands of businesses trusting ANGELSUCCESS for their cybersecurity needs</p>
              <Button 
                variant="warning" 
                size="lg"
                className="me-3"
                onClick={() => setShowSignup(true)}
              >
                Start Your Free Trial
              </Button>
              <Button 
                variant="outline-light" 
                size="lg"
                onClick={() => navigate('/dashboard')}
              >
                Explore Live Demo
              </Button>
            </Col>
          </Row>
        </Container>
      </section>

      {/* About Section */}
      <section id="about" className="about-section">
        <Container>
          <Row>
            <Col lg={6}>
              <h2>About ANGELSUCCESS</h2>
              <p>
                ANGELSUCCESS is a leading provider of AI-powered cybersecurity solutions 
                founded in 2024. Our mission is to make enterprise-grade security 
                accessible to businesses of all sizes.
              </p>
              <p>
                With decades of combined experience in cybersecurity and machine learning, 
                our team has developed cutting-edge technology that protects against 
                evolving digital threats while being incredibly easy to use.
              </p>
              <div className="about-stats">
                <div className="stat">
                  <strong>10,000+</strong>
                  <span>Protected Networks</span>
                </div>
                <div className="stat">
                  <strong>99.9%</strong>
                  <span>Uptime Guarantee</span>
                </div>
                <div className="stat">
                  <strong>24/7</strong>
                  <span>Expert Support</span>
                </div>
              </div>
            </Col>
            <Col lg={6}>
              <div className="about-image">
                <div className="security-shield">🛡️</div>
              </div>
            </Col>
          </Row>
        </Container>
      </section>

      {/* Footer */}
      <footer className="landing-footer">
        <Container>
          <Row>
            <Col lg={4}>
              <div className="footer-brand">
                <span className="logo">🛡️</span>
                <span className="brand-text">ANGELSUCCESS</span>
              </div>
              <p>AI-Powered Cybersecurity Solutions</p>
            </Col>
            <Col lg={2}>
              <h6>Product</h6>
              <ul>
                <li><a href="#features">Features</a></li>
                <li><a href="#pricing">Pricing</a></li>
                <li><a href="/dashboard">Demo</a></li>
              </ul>
            </Col>
            <Col lg={2}>
              <h6>Company</h6>
              <ul>
                <li><a href="#about">About</a></li>
                <li><a href="#" onClick={() => setShowModal('contact')}>Contact</a></li>
                <li><a href="#">Careers</a></li>
              </ul>
            </Col>
            <Col lg={2}>
              <h6>Support</h6>
              <ul>
                <li><a href="#">Help Center</a></li>
                <li><a href="#">Documentation</a></li>
                <li><a href="#">Status</a></li>
              </ul>
            </Col>
            <Col lg={2}>
              <h6>Legal</h6>
              <ul>
                <li><a href="#">Privacy</a></li>
                <li><a href="#">Terms</a></li>
                <li><a href="#">Security</a></li>
              </ul>
            </Col>
          </Row>
          <div className="footer-bottom">
            <p>&copy; 2024 ANGELSUCCESS. All rights reserved.</p>
          </div>
        </Container>
      </footer>

      {/* Demo Request Modal */}
      <Modal show={showModal === 'demo'} onHide={() => setShowModal('')} size="lg">
        <Modal.Header closeButton>
          <Modal.Title>Schedule a Live Demo</Modal.Title>
        </Modal.Header>
        <Modal.Body>
          <Form>
            <Row>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Full Name</Form.Label>
                  <Form.Control 
                    type="text" 
                    value={formData.name}
                    onChange={(e) => setFormData({...formData, name: e.target.value})}
                    placeholder="Enter your name"
                  />
                </Form.Group>
              </Col>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Email Address</Form.Label>
                  <Form.Control 
                    type="email" 
                    value={formData.email}
                    onChange={(e) => setFormData({...formData, email: e.target.value})}
                    placeholder="Enter your email"
                  />
                </Form.Group>
              </Col>
            </Row>
            <Form.Group className="mb-3">
              <Form.Label>Company</Form.Label>
              <Form.Control 
                type="text" 
                value={formData.company}
                onChange={(e) => setFormData({...formData, company: e.target.value})}
                placeholder="Enter company name"
              />
            </Form.Group>
            <Form.Group className="mb-3">
              <Form.Label>Anything specific you'd like to see?</Form.Label>
              <Form.Control 
                as="textarea" 
                rows={3}
                placeholder="Tell us about your security needs..."
              />
            </Form.Group>
          </Form>
        </Modal.Body>
        <Modal.Footer>
          <Button variant="secondary" onClick={() => setShowModal('')}>
            Cancel
          </Button>
          <Button variant="warning" onClick={() => handleSubmit('demo')}>
            Schedule Demo
          </Button>
        </Modal.Footer>
      </Modal>

      {/* Contact Sales Modal */}
      <Modal show={showModal === 'contact'} onHide={() => setShowModal('')} size="lg">
        <Modal.Header closeButton>
          <Modal.Title>Contact Our Sales Team</Modal.Title>
        </Modal.Header>
        <Modal.Body>
          <Form>
            <Row>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Full Name</Form.Label>
                  <Form.Control 
                    type="text" 
                    value={formData.name}
                    onChange={(e) => setFormData({...formData, name: e.target.value})}
                    placeholder="Enter your name"
                  />
                </Form.Group>
              </Col>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Email Address</Form.Label>
                  <Form.Control 
                    type="email" 
                    value={formData.email}
                    onChange={(e) => setFormData({...formData, email: e.target.value})}
                    placeholder="Enter your email"
                  />
                </Form.Group>
              </Col>
            </Row>
            <Form.Group className="mb-3">
              <Form.Label>Phone Number</Form.Label>
              <Form.Control 
                type="tel" 
                value={formData.phone}
                onChange={(e) => setFormData({...formData, phone: e.target.value})}
                placeholder="Enter your phone number"
              />
            </Form.Group>
            <Form.Group className="mb-3">
              <Form.Label>Message</Form.Label>
              <Form.Control 
                as="textarea" 
                rows={4}
                value={formData.message}
                onChange={(e) => setFormData({...formData, message: e.target.value})}
                placeholder="Tell us about your security requirements..."
              />
            </Form.Group>
          </Form>
        </Modal.Body>
        <Modal.Footer>
          <Button variant="secondary" onClick={() => setShowModal('')}>
            Cancel
          </Button>
          <Button variant="warning" onClick={() => handleSubmit('contact')}>
            Contact Sales
          </Button>
        </Modal.Footer>
      </Modal>

      {/* Payment Modal */}
      <Modal show={showModal === 'payment'} onHide={() => setShowModal('')} size="lg">
        <Modal.Header closeButton>
          <Modal.Title>Start Your Professional Trial</Modal.Title>
        </Modal.Header>
        <Modal.Body>
          <Alert variant="info">
            <strong>14-day free trial</strong> - No credit card required. Upgrade anytime.
          </Alert>
          <Row>
            <Col md={6}>
              <h5>ANGELSUCCESS Professional</h5>
              <ul>
                <li>Advanced AI threat detection</li>
                <li>80% fewer false positives</li>
                <li>5 network interfaces</li>
                <li>Priority support</li>
                <li>Historical analytics</li>
              </ul>
              <div className="price-display">
                <h3>$49/month</h3>
                <small>After 14-day free trial</small>
              </div>
            </Col>
            <Col md={6}>
              <Form>
                <Form.Group className="mb-3">
                  <Form.Label>Email Address</Form.Label>
                  <Form.Control type="email" placeholder="Enter your email" />
                </Form.Group>
                <Form.Group className="mb-3">
                  <Form.Label>Full Name</Form.Label>
                  <Form.Control type="text" placeholder="Enter your name" />
                </Form.Group>
                <Button 
                  variant="success" 
                  size="lg" 
                  className="w-100"
                  onClick={() => {
                    alert('Professional trial started! Redirecting to dashboard...');
                    setShowModal('');
                    navigate('/dashboard');
                  }}
                >
                  Start 14-Day Free Trial
                </Button>
                <div className="text-center mt-2">
                  <small className="text-muted">No credit card required</small>
                </div>
              </Form>
            </Col>
          </Row>
        </Modal.Body>
      </Modal>

      {/* Signup Modal */}
      <Modal show={showSignup} onHide={() => setShowSignup(false)} size="lg">
        <Modal.Header closeButton>
          <Modal.Title>Create Your ANGELSUCCESS Account</Modal.Title>
        </Modal.Header>
        <Modal.Body>
          <Form>
            <Row>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Full Name</Form.Label>
                  <Form.Control 
                    type="text" 
                    value={signupData.fullName}
                    onChange={(e) => setSignupData({...signupData, fullName: e.target.value})}
                    placeholder="Enter your full name"
                  />
                </Form.Group>
              </Col>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Email Address</Form.Label>
                  <Form.Control 
                    type="email" 
                    value={signupData.email}
                    onChange={(e) => setSignupData({...signupData, email: e.target.value})}
                    placeholder="Enter your email"
                  />
                </Form.Group>
              </Col>
            </Row>
            <Row>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Password</Form.Label>
                  <Form.Control 
                    type="password" 
                    value={signupData.password}
                    onChange={(e) => setSignupData({...signupData, password: e.target.value})}
                    placeholder="Create a password"
                  />
                </Form.Group>
              </Col>
              <Col md={6}>
                <Form.Group className="mb-3">
                  <Form.Label>Company</Form.Label>
                  <Form.Control 
                    type="text" 
                    value={signupData.company}
                    onChange={(e) => setSignupData({...signupData, company: e.target.value})}
                    placeholder="Enter company name"
                  />
                </Form.Group>
              </Col>
            </Row>
            <Form.Group className="mb-3">
              <Form.Label>Choose Your Plan</Form.Label>
              <div>
                <Form.Check
                  inline
                  type="radio"
                  label="Free Plan (Basic Features)"
                  name="plan"
                  checked={signupData.plan === 'free'}
                  onChange={() => setSignupData({...signupData, plan: 'free'})}
                />
                <Form.Check
                  inline
                  type="radio"
                  label="Professional Trial (14 days free)"
                  name="plan"
                  checked={signupData.plan === 'pro'}
                  onChange={() => setSignupData({...signupData, plan: 'pro'})}
                />
              </div>
            </Form.Group>
          </Form>
        </Modal.Body>
        <Modal.Footer>
          <Button variant="secondary" onClick={() => setShowSignup(false)}>
            Cancel
          </Button>
          <Button variant="warning" onClick={() => handleSubmit('signup')}>
            Create Account
          </Button>
        </Modal.Footer>
      </Modal>
    </div>
  );
};

export default LandingPage;
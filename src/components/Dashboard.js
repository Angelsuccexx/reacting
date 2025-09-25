import React, { useState, useEffect, useCallback } from 'react';
import { 
  Container, Row, Col, Card, Button, Table, Badge, Alert, 
  Spinner, Modal, Form, ProgressBar, Nav, Dropdown
} from 'react-bootstrap';
import { 
  Shield, Activity, Globe, Cpu, Server, AlertTriangle, 
  TrendingUp, Zap, Clock, MapPin, BarChart3, Settings,
  Bell, User, Filter, Search, Play, StopCircle, Eye,
  Network, Lock, ShieldCheck, Radar, Database, Cloud,
  ArrowUpRight, ArrowDownLeft, Wifi, HardDrive
} from 'lucide-react';

const CyberSecurityCurve = () => {
  const [dashboardData, setDashboardData] = useState(null);
  const [isMonitoring, setIsMonitoring] = useState(false);
  const [loading, setLoading] = useState(true);
  const [activeView, setActiveView] = useState('overview');
  const [timeRange, setTimeRange] = useState('24h');
  const [realTimePackets, setRealTimePackets] = useState([]);
  const [networkActivity, setNetworkActivity] = useState([]);

  // Professional data structure for enterprise cybersecurity
  const defaultData = {
    monitoring_status: false,
    security_metrics: {
      threats_blocked: 0,
      incidents_detected: 0,
      false_positives: 0,
      detection_accuracy: 0,
      response_time: 0,
      packets_analyzed: 0,
      encrypted_sessions: 0
    },
    network_insights: {
      total_traffic: 0,
      suspicious_flows: 0,
      encrypted_traffic: 0,
      bandwidth_usage: 0,
      active_connections: 0,
      packet_rate: 0
    },
    threat_intelligence: {
      active_threats: [],
      threat_level: 'low',
      trending_attacks: [],
      zero_day_alerts: 0,
      threat_evolution: []
    },
    system_health: {
      cpu: 0,
      memory: 0,
      storage: 0,
      network_latency: 0,
      throughput: 0
    },
    real_time_events: [],
    security_posture: {
      score: 0,
      level: 'inactive',
      recommendations: [],
      risk_assessment: 'low'
    },
    live_metrics: {
      packets_per_second: 0,
      active_threats: 0,
      network_throughput: 0,
      system_load: 0
    }
  };

  // Enhanced mock data with realistic cybersecurity metrics
  const generateMockData = () => ({
    ...defaultData,
    monitoring_status: isMonitoring,
    security_metrics: {
      threats_blocked: isMonitoring ? Math.floor(Math.random() * 150) + 50 : 0,
      incidents_detected: isMonitoring ? Math.floor(Math.random() * 25) + 5 : 0,
      false_positives: isMonitoring ? Math.floor(Math.random() * 5) : 0,
      detection_accuracy: isMonitoring ? 97 + Math.floor(Math.random() * 3) : 0,
      response_time: isMonitoring ? Math.floor(Math.random() * 200) + 50 : 0,
      packets_analyzed: isMonitoring ? Math.floor(Math.random() * 1000000) + 500000 : 0,
      encrypted_sessions: isMonitoring ? Math.floor(Math.random() * 1000) + 500 : 0
    },
    network_insights: {
      total_traffic: isMonitoring ? Math.floor(Math.random() * 1000000) + 500000 : 0,
      suspicious_flows: isMonitoring ? Math.floor(Math.random() * 50) + 10 : 0,
      encrypted_traffic: isMonitoring ? 85 + Math.floor(Math.random() * 10) : 0,
      bandwidth_usage: isMonitoring ? Math.floor(Math.random() * 60) + 20 : 0,
      active_connections: isMonitoring ? Math.floor(Math.random() * 500) + 100 : 0,
      packet_rate: isMonitoring ? Math.floor(Math.random() * 1000) + 500 : 0
    },
    threat_intelligence: {
      active_threats: [
        { type: 'DDoS Attack', severity: 'high', count: 12, trend: 'increasing', source: 'External' },
        { type: 'Malware Injection', severity: 'critical', count: 8, trend: 'stable', source: 'Email' },
        { type: 'Phishing Campaign', severity: 'high', count: 15, trend: 'increasing', source: 'External' },
        { type: 'Brute Force Attempt', severity: 'medium', count: 6, trend: 'decreasing', source: 'Internal' },
        { type: 'Port Scanning', severity: 'medium', count: 23, trend: 'increasing', source: 'External' }
      ],
      threat_level: isMonitoring ? ['low', 'medium', 'high', 'critical'][Math.floor(Math.random() * 4)] : 'low',
      zero_day_alerts: isMonitoring ? Math.floor(Math.random() * 3) : 0,
      threat_evolution: generateThreatEvolution()
    },
    real_time_events: generateRealTimeEvents(),
    security_posture: {
      score: isMonitoring ? 85 + Math.floor(Math.random() * 15) : 0,
      level: isMonitoring ? ['excellent', 'good', 'fair', 'poor'][Math.floor(Math.random() * 4)] : 'inactive',
      recommendations: [
        'Update firewall rules for subnet 192.168.1.0/24',
        'Review privileged access controls',
        'Patch CVE-2024-1234 vulnerability',
        'Enhance email filtering rules'
      ],
      risk_assessment: isMonitoring ? ['low', 'medium', 'high'][Math.floor(Math.random() * 3)] : 'low'
    },
    live_metrics: {
      packets_per_second: isMonitoring ? Math.floor(Math.random() * 5000) + 1000 : 0,
      active_threats: isMonitoring ? Math.floor(Math.random() * 10) + 1 : 0,
      network_throughput: isMonitoring ? Math.floor(Math.random() * 1000) + 500 : 0,
      system_load: isMonitoring ? Math.floor(Math.random() * 30) + 10 : 0
    }
  });

  const generateThreatEvolution = () => {
    return Array.from({ length: 7 }, (_, i) => ({
      day: i + 1,
      threats: Math.floor(Math.random() * 50) + 10,
      severity: ['low', 'medium', 'high'][Math.floor(Math.random() * 3)]
    }));
  };

  const generateRealTimeEvents = () => {
    if (!isMonitoring) return [];
    
    const events = [
      { 
        type: 'threat_detected', 
        message: 'Suspicious port scan detected from 192.168.1.105', 
        severity: 'medium', 
        timestamp: new Date(),
        source: '192.168.1.105',
        action: 'Blocked'
      },
      { 
        type: 'anomaly', 
        message: 'Unusual outbound traffic pattern to external IP', 
        severity: 'high', 
        timestamp: new Date(),
        source: 'Internal Network',
        action: 'Monitoring'
      },
      { 
        type: 'system', 
        message: 'Threat intelligence database updated', 
        severity: 'low', 
        timestamp: new Date(),
        source: 'System',
        action: 'Completed'
      },
      { 
        type: 'incident', 
        message: 'Multiple failed login attempts on admin account', 
        severity: 'high', 
        timestamp: new Date(),
        source: '192.168.1.102',
        action: 'Alerted'
      }
    ];
    
    return events.slice(0, Math.floor(Math.random() * events.length) + 1);
  };

  // Real-time packet simulation
  useEffect(() => {
    if (!isMonitoring) return;

    const packetInterval = setInterval(() => {
      const newPacket = {
        id: Date.now(),
        timestamp: new Date(),
        source: `192.168.1.${Math.floor(Math.random() * 255)}`,
        destination: `10.0.0.${Math.floor(Math.random() * 255)}`,
        protocol: ['TCP', 'UDP', 'HTTP', 'HTTPS'][Math.floor(Math.random() * 4)],
        size: Math.floor(Math.random() * 1500) + 100,
        threat: Math.random() > 0.9 ? 'Suspicious' : 'Normal'
      };

      setRealTimePackets(prev => [newPacket, ...prev.slice(0, 9)]);
    }, 800);

    return () => clearInterval(packetInterval);
  }, [isMonitoring]);

  // Network activity simulation
  useEffect(() => {
    if (!isMonitoring) return;

    const activityInterval = setInterval(() => {
      const newActivity = {
        id: Date.now(),
        timestamp: new Date(),
        type: ['Connection', 'Data Transfer', 'Security Scan', 'Threat Check'][Math.floor(Math.random() * 4)],
        status: ['Active', 'Completed', 'Warning', 'Critical'][Math.floor(Math.random() * 4)],
        duration: Math.floor(Math.random() * 5000) + 1000
      };

      setNetworkActivity(prev => [newActivity, ...prev.slice(0, 4)]);
    }, 1500);

    return () => clearInterval(activityInterval);
  }, [isMonitoring]);

  useEffect(() => {
    const loadData = () => {
      setDashboardData(generateMockData());
      setLoading(false);
    };

    loadData();
    const interval = setInterval(loadData, 5000);
    return () => clearInterval(interval);
  }, [isMonitoring]);

  const toggleMonitoring = () => {
    setIsMonitoring(!isMonitoring);
    if (!isMonitoring) {
      setRealTimePackets([]);
      setNetworkActivity([]);
    }
  };

  const getSeverityColor = (severity) => {
    const colors = {
      critical: 'danger',
      high: 'danger',
      medium: 'warning',
      low: 'info'
    };
    return colors[severity] || 'secondary';
  };

  const getThreatLevelColor = (level) => {
    const colors = {
      critical: 'danger',
      high: 'danger',
      medium: 'warning',
      low: 'success',
      excellent: 'success',
      good: 'info',
      fair: 'warning',
      poor: 'danger',
      inactive: 'secondary'
    };
    return colors[level] || 'secondary';
  };

  const formatBytes = (bytes) => {
    const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB'];
    if (bytes === 0) return '0 Bytes';
    const i = parseInt(Math.floor(Math.log(bytes) / Math.log(1024)));
    return Math.round(bytes / Math.pow(1024, i) * 100) / 100 + ' ' + sizes[i];
  };

  if (loading) {
    return (
      <div className="min-vh-100 bg-gray-900 d-flex align-items-center justify-content-center">
        <div className="text-center text-light">
          <Spinner animation="border" variant="primary" className="mb-3" />
          <div className="mt-3">
            <h4 className="fw-light">CyberSecurity Curve</h4>
            <p className="text-muted">Initializing enterprise security platform...</p>
          </div>
        </div>
      </div>
    );
  }

  const data = dashboardData || defaultData;

  return (
    <div className="cybersecurity-enterprise bg-gray-900 text-light min-vh-100">
      {/* Enhanced Header */}
      <nav className="navbar navbar-dark bg-gray-800 border-bottom border-gray-700 py-2">
        <Container fluid>
          <div className="d-flex align-items-center">
            <div className="navbar-brand d-flex align-items-center">
              <div className="bg-gradient-primary rounded p-2 me-3">
                <ShieldCheck className="text-white" size={28} />
              </div>
              <div>
                <span className="h5 mb-0 fw-bold">CyberSecurity Curve</span>
                <small className="text-muted d-block">Enterprise Threat Management</small>
              </div>
            </div>
            
            <Nav className="ms-5">
              <Nav.Link 
                active={activeView === 'overview'} 
                onClick={() => setActiveView('overview')}
                className="text-light px-3 py-2 rounded"
                style={{ 
                  background: activeView === 'overview' ? 'rgba(255,255,255,0.1)' : 'transparent',
                  fontWeight: activeView === 'overview' ? '600' : '400'
                }}
              >
                <BarChart3 size={16} className="me-2" />
                Overview
              </Nav.Link>
              <Nav.Link 
                active={activeView === 'threats'} 
                onClick={() => setActiveView('threats')}
                className="text-light px-3 py-2 rounded"
                style={{ 
                  background: activeView === 'threats' ? 'rgba(255,255,255,0.1)' : 'transparent',
                  fontWeight: activeView === 'threats' ? '600' : '400'
                }}
              >
                <AlertTriangle size={16} className="me-2" />
                Threat Intelligence
              </Nav.Link>
              <Nav.Link 
                active={activeView === 'network'} 
                onClick={() => setActiveView('network')}
                className="text-light px-3 py-2 rounded"
                style={{ 
                  background: activeView === 'network' ? 'rgba(255,255,255,0.1)' : 'transparent',
                  fontWeight: activeView === 'network' ? '600' : '400'
                }}
              >
                <Network size={16} className="me-2" />
                Network Analysis
              </Nav.Link>
              <Nav.Link 
                active={activeView === 'system'} 
                onClick={() => setActiveView('system')}
                className="text-light px-3 py-2 rounded"
                style={{ 
                  background: activeView === 'system' ? 'rgba(255,255,255,0.1)' : 'transparent',
                  fontWeight: activeView === 'system' ? '600' : '400'
                }}
              >
                <Server size={16} className="me-2" />
                System Health
              </Nav.Link>
            </Nav>
          </div>

          <div className="d-flex align-items-center">
            <div className="search-bar bg-gray-700 rounded px-3 py-1 me-3">
              <Search size={16} className="text-muted me-2" />
              <input 
                type="text" 
                className="bg-transparent border-0 text-light" 
                placeholder="Search threats, IPs, events..."
                style={{outline: 'none', width: '220px'}}
              />
            </div>

            <Dropdown className="me-3">
              <Dropdown.Toggle variant="outline-light" size="sm" className="bg-gray-800 border-gray-600">
                <Filter size={14} className="me-1" />
                {timeRange}
              </Dropdown.Toggle>
              <Dropdown.Menu className="bg-gray-800 border-gray-600">
                <Dropdown.Item className="text-light" onClick={() => setTimeRange('1h')}>1 Hour</Dropdown.Item>
                <Dropdown.Item className="text-light" onClick={() => setTimeRange('24h')}>24 Hours</Dropdown.Item>
                <Dropdown.Item className="text-light" onClick={() => setTimeRange('7d')}>7 Days</Dropdown.Item>
                <Dropdown.Item className="text-light" onClick={() => setTimeRange('30d')}>30 Days</Dropdown.Item>
              </Dropdown.Menu>
            </Dropdown>

            <Button 
              variant={isMonitoring ? "outline-danger" : "outline-success"} 
              size="sm"
              onClick={toggleMonitoring}
              className="fw-medium"
            >
              {isMonitoring ? <StopCircle size={14} /> : <Play size={14} />}
              <span className="ms-1">{isMonitoring ? 'Stop' : 'Start'} Monitoring</span>
            </Button>
          </div>
        </Container>
      </nav>

      {/* Enhanced Status Bar */}
      <Container fluid className="py-3">
        <Row className="mb-4">
          <Col>
            <Card className="bg-gray-800 border-gray-700">
              <Card.Body className="py-3">
                <div className="d-flex justify-content-between align-items-center">
                  <div className="d-flex align-items-center">
                    <Badge bg={isMonitoring ? 'success' : 'danger'} className="me-4 py-2 px-3">
                      {isMonitoring ? <Activity size={14} /> : <StopCircle size={14} />}
                      <span className="ms-2 fw-medium">{isMonitoring ? 'LIVE MONITORING' : 'SYSTEM OFFLINE'}</span>
                    </Badge>
                    
                    <div className="d-flex align-items-center me-4">
                      <Shield size={16} className="me-2 text-info" />
                      <span className="text-muted me-2">Security Posture:</span>
                      <Badge bg={getThreatLevelColor(data.security_posture.level)} className="fw-medium">
                        {data.security_posture.score}/100 • {data.security_posture.level.toUpperCase()}
                      </Badge>
                    </div>

                    <div className="d-flex align-items-center me-4">
                      <Lock size={16} className="me-2 text-success" />
                      <span className="text-muted me-2">Threats Blocked:</span>
                      <span className="fw-medium text-light">{data.security_metrics.threats_blocked}</span>
                    </div>

                    <div className="d-flex align-items-center">
                      <Zap size={16} className="me-2 text-warning" />
                      <span className="text-muted me-2">Avg Response:</span>
                      <span className="fw-medium text-light">{data.security_metrics.response_time}ms</span>
                    </div>
                  </div>

                  <div className="d-flex align-items-center">
                    <div className="d-flex align-items-center me-4">
                      <Wifi size={16} className="me-2 text-info" />
                      <span className="text-muted me-2">Live Packets:</span>
                      <span className="fw-medium text-light">{data.live_metrics.packets_per_second}/sec</span>
                    </div>
                    
                    <div className="d-flex align-items-center">
                      <Bell size={16} className="text-warning me-2" />
                      <span className="text-muted me-2">Active Alerts:</span>
                      <Badge bg="warning" className="fw-medium">{data.real_time_events.length}</Badge>
                    </div>
                  </div>
                </div>
              </Card.Body>
            </Card>
          </Col>
        </Row>

        {/* Real-time Activity Section */}
        <Row className="mb-4">
          <Col lg={8}>
            <Card className="bg-gray-800 border-gray-700 h-100">
              <Card.Header className="bg-gray-700 border-gray-600 d-flex justify-content-between align-items-center py-3">
                <h6 className="mb-0 fw-medium">
                  <Activity size={18} className="me-2 text-primary" />
                  Real-time Network Activity
                </h6>
                <Badge bg="primary" className="fw-medium">
                  {realTimePackets.length} Live Packets
                </Badge>
              </Card.Header>
              <Card.Body className="p-0">
                <div style={{ maxHeight: '200px', overflowY: 'auto' }}>
                  <Table striped hover variant="dark" className="mb-0">
                    <thead className="bg-gray-700">
                      <tr>
                        <th className="py-2">Time</th>
                        <th className="py-2">Source</th>
                        <th className="py-2">Destination</th>
                        <th className="py-2">Protocol</th>
                        <th className="py-2">Size</th>
                        <th className="py-2">Status</th>
                      </tr>
                    </thead>
                    <tbody>
                      {realTimePackets.map((packet) => (
                        <tr key={packet.id}>
                          <td className="py-2">
                            <small>{packet.timestamp.toLocaleTimeString()}</small>
                          </td>
                          <td className="py-2">
                            <div className="d-flex align-items-center">
                              <ArrowUpRight size={12} className="text-success me-1" />
                              <small>{packet.source}</small>
                            </div>
                          </td>
                          <td className="py-2">
                            <div className="d-flex align-items-center">
                              <ArrowDownLeft size={12} className="text-info me-1" />
                              <small>{packet.destination}</small>
                            </div>
                          </td>
                          <td className="py-2">
                            <Badge bg="outline-secondary" className="fw-normal">
                              {packet.protocol}
                            </Badge>
                          </td>
                          <td className="py-2">
                            <small>{packet.size}B</small>
                          </td>
                          <td className="py-2">
                            <Badge bg={packet.threat === 'Suspicious' ? 'warning' : 'success'} className="fw-normal">
                              {packet.threat}
                            </Badge>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </Table>
                </div>
              </Card.Body>
            </Card>
          </Col>

          <Col lg={4}>
            <Card className="bg-gray-800 border-gray-700 h-100">
              <Card.Header className="bg-gray-700 border-gray-600 py-3">
                <h6 className="mb-0 fw-medium">
                  <TrendingUp size={18} className="me-2 text-success" />
                  Live Metrics
                </h6>
              </Card.Header>
              <Card.Body>
                <div className="mb-3">
                  <div className="d-flex justify-content-between align-items-center mb-2">
                    <small className="text-muted">Packet Rate</small>
                    <small className="fw-medium">{data.live_metrics.packets_per_second}/sec</small>
                  </div>
                  <ProgressBar 
                    variant="info" 
                    now={Math.min((data.live_metrics.packets_per_second / 5000) * 100, 100)} 
                    className="mb-3"
                  />
                </div>

                <div className="mb-3">
                  <div className="d-flex justify-content-between align-items-center mb-2">
                    <small className="text-muted">Network Throughput</small>
                    <small className="fw-medium">{formatBytes(data.live_metrics.network_throughput)}/s</small>
                  </div>
                  <ProgressBar 
                    variant="success" 
                    now={Math.min((data.live_metrics.network_throughput / 1000) * 100, 100)} 
                    className="mb-3"
                  />
                </div>

                <div className="mb-3">
                  <div className="d-flex justify-content-between align-items-center mb-2">
                    <small className="text-muted">Active Threats</small>
                    <small className="fw-medium text-warning">{data.live_metrics.active_threats}</small>
                  </div>
                  <ProgressBar 
                    variant="warning" 
                    now={Math.min((data.live_metrics.active_threats / 10) * 100, 100)} 
                  />
                </div>
              </Card.Body>
            </Card>
          </Col>
        </Row>

        {/* Enhanced Main Dashboard Grid */}
        <Row className="mb-4">
          <Col lg={3} md={6} className="mb-4">
            <Card className="bg-gray-800 border-start border-primary border-4 h-100">
              <Card.Body className="p-3">
                <div className="d-flex justify-content-between align-items-start">
                  <div>
                    <h6 className="text-primary fw-medium mb-1">Threat Detection</h6>
                    <h3 className="text-light fw-bold">{data.security_metrics.detection_accuracy}%</h3>
                    <small className="text-muted">AI-Powered Accuracy</small>
                  </div>
                  <div className="bg-primary bg-opacity-10 p-2 rounded">
                    <Radar size={24} className="text-primary" />
                  </div>
                </div>
                <ProgressBar 
                  variant="primary" 
                  now={data.security_metrics.detection_accuracy} 
                  className="mt-2"
                />
              </Card.Body>
            </Card>
          </Col>

          <Col lg={3} md={6} className="mb-4">
            <Card className="bg-gray-800 border-start border-warning border-4 h-100">
              <Card.Body className="p-3">
                <div className="d-flex justify-content-between align-items-start">
                  <div>
                    <h6 className="text-warning fw-medium mb-1">Network Traffic</h6>
                    <h3 className="text-light fw-bold">
                      {formatBytes(data.network_insights.total_traffic)}
                    </h3>
                    <small className="text-muted">Total Analyzed</small>
                  </div>
                  <div className="bg-warning bg-opacity-10 p-2 rounded">
                    <Network size={24} className="text-warning" />
                  </div>
                </div>
                <div className="text-warning small mt-2">
                  <TrendingUp size={14} className="me-1" />
                  {data.network_insights.packet_rate} packets/sec
                </div>
              </Card.Body>
            </Card>
          </Col>

          <Col lg={3} md={6} className="mb-4">
            <Card className="bg-gray-800 border-start border-success border-4 h-100">
              <Card.Body className="p-3">
                <div className="d-flex justify-content-between align-items-start">
                  <div>
                    <h6 className="text-success fw-medium mb-1">Encrypted Traffic</h6>
                    <h3 className="text-light fw-bold">{data.network_insights.encrypted_traffic}%</h3>
                    <small className="text-muted">Secure Sessions</small>
                  </div>
                  <div className="bg-success bg-opacity-10 p-2 rounded">
                    <Lock size={24} className="text-success" />
                  </div>
                </div>
                <ProgressBar 
                  variant="success" 
                  now={data.network_insights.encrypted_traffic} 
                  className="mt-2"
                />
              </Card.Body>
            </Card>
          </Col>

          <Col lg={3} md={6} className="mb-4">
            <Card className="bg-gray-800 border-start border-info border-4 h-100">
              <Card.Body className="p-3">
                <div className="d-flex justify-content-between align-items-start">
                  <div>
                    <h6 className="text-info fw-medium mb-1">System Health</h6>
                    <h3 className="text-light fw-bold">
                      {100 - Math.max(data.system_health.cpu, data.system_health.memory)}%
                    </h3>
                    <small className="text-muted">Performance Score</small>
                  </div>
                  <div className="bg-info bg-opacity-10 p-2 rounded">
                    <Cpu size={24} className="text-info" />
                  </div>
                </div>
                <div className="small text-muted mt-2">
                  CPU: {data.system_health.cpu}% | Memory: {data.system_health.memory}%
                </div>
              </Card.Body>
            </Card>
          </Col>
        </Row>

        {/* Threat Intelligence Section */}
        <Row className="mb-4">
          <Col lg={8}>
            <Card className="bg-gray-800 border-gray-700 h-100">
              <Card.Header className="bg-gray-700 border-gray-600 d-flex justify-content-between align-items-center py-3">
                <h6 className="mb-0 fw-medium">
                  <AlertTriangle size={18} className="me-2 text-warning" />
                  Active Threat Intelligence
                </h6>
                <Badge bg="warning" className="fw-medium">
                  {data.threat_intelligence.active_threats.length} Active Threats
                </Badge>
              </Card.Header>
              <Card.Body className="p-0">
                <Table striped hover variant="dark" className="mb-0">
                  <thead className="bg-gray-700">
                    <tr>
                      <th className="py-3">Threat Type</th>
                      <th className="py-3">Severity</th>
                      <th className="py-3">Count</th>
                      <th className="py-3">Trend</th>
                      <th className="py-3">Source</th>
                      <th className="py-3">Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    {data.threat_intelligence.active_threats.map((threat, index) => (
                      <tr key={index}>
                        <td className="py-2">
                          <div className="d-flex align-items-center">
                            {threat.severity === 'critical' && <AlertTriangle size={14} className="text-danger me-2" />}
                            {threat.severity === 'high' && <AlertTriangle size={14} className="text-warning me-2" />}
                            <span className="fw-medium">{threat.type}</span>
                          </div>
                        </td>
                        <td className="py-2">
                          <Badge bg={getSeverityColor(threat.severity)} className="fw-medium">
                            {threat.severity.toUpperCase()}
                          </Badge>
                        </td>
                        <td className="py-2 fw-medium">{threat.count}</td>
                        <td className="py-2">
                          <TrendingUp 
                            size={14} 
                            className={
                              threat.trend === 'increasing' ? 'text-danger' : 
                              threat.trend === 'decreasing' ? 'text-success' : 'text-warning'
                            } 
                          />
                        </td>
                        <td className="py-2">
                          <small className="text-muted">{threat.source}</small>
                        </td>
                        <td className="py-2">
                          <Badge bg="outline-warning" className="fw-normal">Monitoring</Badge>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </Table>
              </Card.Body>
            </Card>
          </Col>

          <Col lg={4}>
            <Card className="bg-gray-800 border-gray-700 h-100">
              <Card.Header className="bg-gray-700 border-gray-600 py-3">
                <h6 className="mb-0 fw-medium">
                  <ShieldCheck size={18} className="me-2 text-info" />
                  Security Posture
                </h6>
              </Card.Header>
              <Card.Body>
                <div className="text-center mb-4">
                  <div className="position-relative d-inline-block mb-3">
                    <div className="display-4 fw-bold text-primary">{data.security_posture.score}</div>
                    <div className="text-muted">/100</div>
                  </div>
                  <div>
                    <Badge bg={getThreatLevelColor(data.security_posture.level)} className="fw-medium px-3 py-2">
                      {data.security_posture.level.toUpperCase()} RISK LEVEL
                    </Badge>
                  </div>
                </div>

                <h6 className="text-muted mb-3 fw-medium">Security Recommendations</h6>
                {data.security_posture.recommendations.map((rec, index) => (
                  <div key={index} className="d-flex align-items-center mb-2 p-2 rounded bg-gray-700">
                    <div className="bg-primary rounded-circle me-3" style={{width: '8px', height: '8px'}}></div>
                    <small className="text-light">{rec}</small>
                  </div>
                ))}
              </Card.Body>
            </Card>
          </Col>
        </Row>

        {/* Real-time Events and System Metrics */}
        <Row>
          <Col lg={6}>
            <Card className="bg-gray-800 border-gray-700 h-100">
              <Card.Header className="bg-gray-700 border-gray-600 d-flex justify-content-between align-items-center py-3">
                <h6 className="mb-0 fw-medium">
                  <Bell size={18} className="me-2 text-warning" />
                  Security Events Timeline
                </h6>
                <Badge bg="secondary" className="fw-medium">{data.real_time_events.length}</Badge>
              </Card.Header>
              <Card.Body style={{maxHeight: '300px', overflowY: 'auto'}}>
                {data.real_time_events.length === 0 ? (
                  <div className="text-center text-muted py-4">
                    <p>No recent security events</p>
                    <small>All systems operating normally</small>
                  </div>
                ) : (
                  data.real_time_events.map((event, index) => (
                    <div key={index} className="d-flex justify-content-between align-items-center border-bottom border-gray-700 py-3">
                      <div className="d-flex align-items-center">
                        <div className={`bg-${getSeverityColor(event.severity)} bg-opacity-10 p-2 rounded me-3`}>
                          <AlertTriangle size={14} className={`text-${getSeverityColor(event.severity)}`} />
                        </div>
                        <div>
                          <div className="fw-medium">{event.message}</div>
                          <small className="text-muted">Source: {event.source}</small>
                        </div>
                      </div>
                      <div className="text-end">
                        <Badge bg={getSeverityColor(event.severity)} className="mb-1">
                          {event.action}
                        </Badge>
                        <div>
                          <small className="text-muted">{event.timestamp.toLocaleTimeString()}</small>
                        </div>
                      </div>
                    </div>
                  ))
                )}
              </Card.Body>
            </Card>
          </Col>

          <Col lg={6}>
            <Card className="bg-gray-800 border-gray-700 h-100">
              <Card.Header className="bg-gray-700 border-gray-600 py-3">
                <h6 className="mb-0 fw-medium">
                  <Server size={18} className="me-2 text-success" />
                  System Performance Metrics
                </h6>
              </Card.Header>
              <Card.Body>
                <div className="mb-4">
                  <div className="d-flex justify-content-between mb-2">
                    <small className="text-muted fw-medium">CPU Utilization</small>
                    <small className="fw-bold">{data.system_health.cpu}%</small>
                  </div>
                  <ProgressBar 
                    variant={data.system_health.cpu > 80 ? 'danger' : 'success'}
                    now={data.system_health.cpu}
                    className="mb-3"
                  />
                </div>

                <div className="mb-4">
                  <div className="d-flex justify-content-between mb-2">
                    <small className="text-muted fw-medium">Memory Usage</small>
                    <small className="fw-bold">{data.system_health.memory}%</small>
                  </div>
                  <ProgressBar 
                    variant={data.system_health.memory > 80 ? 'warning' : 'info'}
                    now={data.system_health.memory}
                    className="mb-3"
                  />
                </div>

                <div className="mb-4">
                  <div className="d-flex justify-content-between mb-2">
                    <small className="text-muted fw-medium">Network Latency</small>
                    <small className="fw-bold">{data.system_health.network_latency}ms</small>
                  </div>
                                    <ProgressBar 
                    variant={data.system_health.network_latency > 100 ? 'danger' : 'success'}
                    now={Math.min(data.system_health.network_latency, 100)}
                    className="mb-3"
                  />
                </div>

                <div className="mb-4">
                  <div className="d-flex justify-content-between mb-2">
                    <small className="text-muted fw-medium">Storage Capacity</small>
                    <small className="fw-bold">{data.system_health.storage}% Used</small>
                  </div>
                  <ProgressBar 
                    variant={data.system_health.storage > 90 ? 'danger' : 'secondary'}
                    now={data.system_health.storage}
                    className="mb-3"
                  />
                </div>

                <div>
                  <div className="d-flex justify-content-between mb-2">
                    <small className="text-muted fw-medium">Throughput</small>
                    <small className="fw-bold">{formatBytes(data.system_health.throughput)}/s</small>
                  </div>
                  <ProgressBar 
                    variant="info"
                    now={Math.min((data.system_health.throughput / 1000000) * 100, 100)}
                  />
                </div>
              </Card.Body>
            </Card>
          </Col>
        </Row>

        {/* Network Activity Feed */}
        <Row className="mt-4">
          <Col lg={12}>
            <Card className="bg-gray-800 border-gray-700">
              <Card.Header className="bg-gray-700 border-gray-600 d-flex justify-content-between align-items-center py-3">
                <h6 className="mb-0 fw-medium">
                  <Globe size={18} className="me-2 text-info" />
                  Network Activity Feed
                </h6>
                <Badge bg="info" className="fw-medium">
                  Real-time Updates
                </Badge>
              </Card.Header>
              <Card.Body className="p-0">
                <div style={{maxHeight: '250px', overflowY: 'auto'}}>
                  <Table striped hover variant="dark" className="mb-0">
                    <thead className="bg-gray-700">
                      <tr>
                        <th className="py-2">Timestamp</th>
                        <th className="py-2">Activity Type</th>
                        <th className="py-2">Status</th>
                        <th className="py-2">Duration</th>
                        <th className="py-2">Details</th>
                      </tr>
                    </thead>
                    <tbody>
                      {networkActivity.map((activity) => (
                        <tr key={activity.id}>
                          <td className="py-2">
                            <small>{activity.timestamp.toLocaleTimeString()}</small>
                          </td>
                          <td className="py-2">
                            <div className="d-flex align-items-center">
                              <Activity size={12} className="text-primary me-2" />
                              <span className="fw-medium">{activity.type}</span>
                            </div>
                          </td>
                          <td className="py-2">
                            <Badge 
                              bg={
                                activity.status === 'Critical' ? 'danger' :
                                activity.status === 'Warning' ? 'warning' :
                                activity.status === 'Active' ? 'success' : 'info'
                              }
                              className="fw-normal"
                            >
                              {activity.status}
                            </Badge>
                          </td>
                          <td className="py-2">
                            <small>{activity.duration}ms</small>
                          </td>
                          <td className="py-2">
                            <Button variant="outline-info" size="sm" className="py-0 px-2">
                              <Eye size={12} className="me-1" />
                              View
                            </Button>
                          </td>
                        </tr>
                      ))}
                      {networkActivity.length === 0 && (
                        <tr>
                          <td colSpan="5" className="text-center text-muted py-4">
                            <Activity size={32} className="mb-2 opacity-25" />
                            <p className="mb-0">No network activity to display</p>
                            <small>Start monitoring to see real-time activity</small>
                          </td>
                        </tr>
                      )}
                    </tbody>
                  </Table>
                </div>
              </Card.Body>
            </Card>
          </Col>
        </Row>

        {/* Footer */}
        <Row className="mt-4">
          <Col>
            <Card className="bg-gray-800 border-gray-700">
              <Card.Body className="text-center py-3">
                <div className="d-flex justify-content-between align-items-center text-muted">
                  <small>
                    <Database size={12} className="me-1" />
                    Last Updated: {new Date().toLocaleTimeString()}
                  </small>
                  <small>
                    <Cloud size={12} className="me-1" />
                    CyberSecurity Curve Enterprise v2.1.4
                  </small>
                  <small>
                    <Shield size={12} className="me-1" />
                    Protected by Advanced Threat Intelligence
                  </small>
                </div>
              </Card.Body>
            </Card>
          </Col>
        </Row>
      </Container>

      {/* Monitoring Control Modal */}
      <Modal show={false} onHide={() => {}} centered className="cyber-modal">
        <Modal.Header closeButton className="bg-gray-800 border-gray-700 text-light">
          <Modal.Title>
            <ShieldCheck size={20} className="me-2" />
            Monitoring Controls
          </Modal.Title>
        </Modal.Header>
        <Modal.Body className="bg-gray-800 text-light">
          <Form>
            <Form.Group className="mb-3">
              <Form.Label>Monitoring Intensity</Form.Label>
              <Form.Range />
            </Form.Group>
            <Form.Group className="mb-3">
              <Form.Label>Alert Threshold</Form.Label>
              <Form.Select className="bg-gray-700 border-gray-600 text-light">
                <option>Low - Minimal Alerts</option>
                <option>Medium - Standard Monitoring</option>
                <option>High - Aggressive Detection</option>
              </Form.Select>
            </Form.Group>
          </Form>
        </Modal.Body>
        <Modal.Footer className="bg-gray-800 border-gray-700">
          <Button variant="secondary">Cancel</Button>
          <Button variant="primary">Apply Settings</Button>
        </Modal.Footer>
      </Modal>
    </div>
  );
};

// Add custom CSS for enhanced styling
const styles = `
.cybersecurity-enterprise {
  font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
}

.bg-gray-900 {
  background-color: #0f172a !important;
}

.bg-gray-800 {
  background-color: #1e293b !important;
}

.bg-gray-700 {
  background-color: #334155 !important;
}

.border-gray-700 {
  border-color: #334155 !important;
}

.border-gray-600 {
  border-color: #475569 !important;
}

.cyber-modal .modal-content {
  background-color: #1e293b;
  border: 1px solid #334155;
}

.search-bar input::placeholder {
  color: #94a3b8 !important;
}

.search-bar input:focus {
  background-color: transparent !important;
  color: #f8fafc !important;
}

.table-dark {
  --bs-table-bg: #1e293b;
  --bs-table-striped-bg: #334155;
  --bs-table-hover-bg: #475569;
}

.progress {
  background-color: #334155;
  height: 6px;
}

.progress-bar {
  border-radius: 2px;
}

.card {
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
  transition: transform 0.2s ease-in-out;
}

.card:hover {
  transform: translateY(-2px);
}

.border-primary { border-color: #3b82f6 !important; }
.border-warning { border-color: #f59e0b !important; }
.border-success { border-color: #10b981 !important; }
.border-info { border-color: #06b6d4 !important; }
.border-danger { border-color: #ef4444 !important; }

.bg-gradient-primary {
  background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
}

.text-primary { color: #3b82f6 !important; }
.text-warning { color: #f59e0b !important; }
.text-success { color: #10b981 !important; }
.text-info { color: #06b6d4 !important; }
.text-danger { color: #ef4444 !important; }
`;

// Inject styles
const styleSheet = document.createElement("style");
styleSheet.innerText = styles;
document.head.appendChild(styleSheet);

export default CyberSecurityCurve;
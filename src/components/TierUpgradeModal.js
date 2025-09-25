// Professional upgrade modal for payments
const TierUpgradeModal = ({ show, onHide, tier }) => {
  return (
    <Modal show={show} onHide={onHide}>
      <Modal.Header>
        <Modal.Title>Upgrade to ANGELSUCCESS {tier}</Modal.Title>
      </Modal.Header>
      <Modal.Body>
        <div className="pricing-card">
          <h3>${tier === 'pro' ? '49' : '199'}/month</h3>
          <ul>
            {tier === 'pro' ? (
              <>
                <li>✓ Advanced AI Models</li>
                <li>✓ 80% Fewer False Positives</li>
                <li>✓ 5 Network Interfaces</li>
                <li>✓ Priority Support</li>
              </>
            ) : (
              <>
                <li>✓ All Pro Features</li>
                <li>✓ Custom AI Training</li>
                <li>✓ Unlimited Interfaces</li>
                <li>✓ 24/7 Enterprise Support</li>
              </>
            )}
          </ul>
          <button className="btn-warning">Start 14-Day Free Trial</button>
        </div>
      </Modal.Body>
    </Modal>
  );
};

export default TierUpgradeModal;
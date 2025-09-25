import React, { useState } from 'react';
import './styles.css';

const SignupPage = ({ onNavigate, onSignup }) => {
    const [formData, setFormData] = useState({
        name: '',
        email: '',
        password: '',
        company: '',
        plan: 'professional'
    });

    const [errors, setErrors] = useState({});
    const [isLoading, setIsLoading] = useState(false);

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    const validateForm = () => {
        const newErrors = {};
        
        if (!formData.name.trim()) newErrors.name = 'Name is required';
        if (!formData.email.trim()) newErrors.email = 'Email is required';
        else if (!/\S+@\S+\.\S+/.test(formData.email)) newErrors.email = 'Email is invalid';
        if (!formData.password) newErrors.password = 'Password is required';
        else if (formData.password.length < 8) newErrors.password = 'Password must be at least 8 characters';
        if (!formData.company.trim()) newErrors.company = 'Company name is required';

        setErrors(newErrors);
        return Object.keys(newErrors).length === 0;
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        
        if (!validateForm()) return;

        setIsLoading(true);
        
        try {
            // Simulate API call
            await new Promise(resolve => setTimeout(resolve, 2000));
            onSignup(formData);
            onNavigate('dashboard');
        } catch (error) {
            setErrors({ submit: 'Signup failed. Please try again.' });
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="signup-page" style={{ minHeight: '100vh', display: 'flex', alignItems: 'center' }}>
            <div className="container" style={{ maxWidth: '500px' }}>
                <div className="card">
                    <h2 style={{ textAlign: 'center', marginBottom: '2rem' }}>Create Your Account</h2>
                    
                    <form onSubmit={handleSubmit}>
                        <div className="form-group">
                            <label className="form-label">Full Name</label>
                            <input
                                type="text"
                                name="name"
                                className="form-input"
                                value={formData.name}
                                onChange={handleChange}
                                placeholder="Enter your full name"
                            />
                            {errors.name && <span style={{ color: 'var(--accent-color)', fontSize: '0.8rem' }}>{errors.name}</span>}
                        </div>

                        <div className="form-group">
                            <label className="form-label">Email Address</label>
                            <input
                                type="email"
                                name="email"
                                className="form-input"
                                value={formData.email}
                                onChange={handleChange}
                                placeholder="Enter your email"
                            />
                            {errors.email && <span style={{ color: 'var(--accent-color)', fontSize: '0.8rem' }}>{errors.email}</span>}
                        </div>

                        <div className="form-group">
                            <label className="form-label">Password</label>
                            <input
                                type="password"
                                name="password"
                                className="form-input"
                                value={formData.password}
                                onChange={handleChange}
                                placeholder="Create a password"
                            />
                            {errors.password && <span style={{ color: 'var(--accent-color)', fontSize: '0.8rem' }}>{errors.password}</span>}
                        </div>

                        <div className="form-group">
                            <label className="form-label">Company</label>
                            <input
                                type="text"
                                name="company"
                                className="form-input"
                                value={formData.company}
                                onChange={handleChange}
                                placeholder="Enter company name"
                            />
                            {errors.company && <span style={{ color: 'var(--accent-color)', fontSize: '0.8rem' }}>{errors.company}</span>}
                        </div>

                        <div className="form-group">
                            <label className="form-label">Plan</label>
                            <select name="plan" className="form-input" value={formData.plan} onChange={handleChange}>
                                <option value="starter">Starter (Up to 10 devices)</option>
                                <option value="professional">Professional (Up to 100 devices)</option>
                                <option value="enterprise">Enterprise (Unlimited devices)</option>
                            </select>
                        </div>

                        {errors.submit && (
                            <div style={{ color: 'var(--accent-color)', textAlign: 'center', marginBottom: '1rem' }}>
                                {errors.submit}
                            </div>
                        )}

                        <button type="submit" className="btn btn-primary" style={{ width: '100%' }} disabled={isLoading}>
                            {isLoading ? 'Creating Account...' : 'Start Free Trial'}
                        </button>
                    </form>

                    <p style={{ textAlign: 'center', marginTop: '1rem', color: 'var(--text-gray)' }}>
                        Already have an account?{' '}
                        <span 
                            style={{ color: 'var(--primary-color)', cursor: 'pointer' }}
                            onClick={() => onNavigate('login')}
                        >
                            Sign in
                        </span>
                    </p>
                </div>
            </div>
        </div>
    );
};

export default SignupPage;
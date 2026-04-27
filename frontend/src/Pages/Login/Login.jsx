import React, { useState } from 'react';
import './Login.css';
import { useNavigate } from 'react-router-dom';
import { Alert, Spin } from 'antd';
import { useTranslation } from 'react-i18next';

export default function Login() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [mode, setMode] = useState('login');
  const [loading, setLoading] = useState(false);
  const [notice, setNotice] = useState(null);
  const navigate = useNavigate();
  const { t } = useTranslation();

  const isPasswordStrong = (pwd) => {
    const strongRegex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$/;
    return strongRegex.test(pwd);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setNotice(null);

    if (!email || !password) {
      setNotice({ type: 'error', message: t('login.errors.required') });
      return;
    }

    if (mode === 'register') {
      if (password !== confirmPassword) {
        setNotice({ type: 'error', message: t('login.errors.passwordMismatch') });
        return;
      }
      if (!isPasswordStrong(password)) {
        setNotice({ type: 'error', message: t('login.errors.weakPassword') });
        return;
      }
    }

    try {
      setLoading(true);
      if (mode === 'register') {
        const response = await fetch('http://localhost:8000/api/user/register', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            email,
            password,
            confirm_password: confirmPassword,
          }),
        });

        const text = await response.text();
        if (response.ok) {
          setNotice({ type: 'success', message: t('login.success.register') });
          setMode('login');
          setConfirmPassword('');
        } else {
          try {
            const errorData = JSON.parse(text);
            setNotice({ type: 'error', message: errorData.detail || t('login.errors.registerFailed') });
          } catch {
            setNotice({ type: 'error', message: text || t('login.errors.registerFailed') });
          }
        }
      } else {
        const response = await fetch('http://localhost:8000/api/user/login', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ email, password }),
        });

        const text = await response.text();
        if (response.ok) {
          const data = JSON.parse(text);
          localStorage.setItem('token', data.access_token);
          localStorage.setItem('userId', data.user.id);
          setNotice({ type: 'success', message: t('login.success.welcome', { email: data.user.email }) });
          navigate('/');
        } else {
          try {
            const errorData = JSON.parse(text);
            setNotice({ type: 'error', message: errorData.detail || t('login.errors.loginFailed') });
          } catch {
            setNotice({ type: 'error', message: text || t('login.errors.loginFailed') });
          }
        }
      }
    } catch (error) {
      console.error(error);
      setNotice({ type: 'error', message: t('login.errors.generic') });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className={`login-container ${mode === 'register' ? 'shift-left' : ''}`}>
      <div className="login-box">
        <div className="login-image">
          <div className="login-brand">GradOut</div>
          <h1>{t('login.brandTitle')}</h1>
          <p>{t('login.brandSubtitle')}</p>
          <div className="login-highlights">
            <span>{t('login.highlights.skills')}</span>
            <span>{t('login.highlights.alumni')}</span>
            <span>{t('login.highlights.courses')}</span>
          </div>
        </div>

        <div className="login-form-box">
          <div className="login-kicker">{t('login.kicker')}</div>
          <h2 className="login-title">{mode === 'login' ? t('login.loginTitle') : t('login.registerTitle')}</h2>
          <p className="login-subtitle">
            {mode === 'login'
              ? t('login.loginSubtitle')
              : t('login.registerSubtitle')}
          </p>
          {notice && (
            <Alert
              className="login-alert"
              type={notice.type}
              message={notice.message}
              showIcon
            />
          )}
          <form onSubmit={handleSubmit} className="login-form">
            <input
              type="email"
              placeholder={t('login.email')}
              className="login-input"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
            <input
              type="password"
              placeholder={t('login.password')}
              className="login-input"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />
            {mode === 'register' && (
              <input
                type="password"
                placeholder={t('login.confirmPassword')}
                className="login-input"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
              />
            )}
            <button type="submit" className="login-button">
              {loading ? <Spin size="small" /> : mode === 'login' ? t('login.loginButton') : t('login.registerButton')}
            </button>
          </form>

          <div className="toggle-text">
            {mode === 'login' ? (
              <p>
                {t('login.noAccount')}{' '}
                <span onClick={() => { setMode('register'); setNotice(null); }} className="toggle-link">
                  {t('login.createOne')}
                </span>
              </p>
            ) : (
              <p>
                {t('login.hasAccount')}{' '}
                <span onClick={() => { setMode('login'); setNotice(null); }} className="toggle-link">
                  {t('login.loginButton')}
                </span>
              </p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

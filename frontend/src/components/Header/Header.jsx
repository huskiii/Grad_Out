import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import './Header.css';

export default function Header() {
  const navigate = useNavigate();
  const { t, i18n } = useTranslation();

  const handleAvatarClick = () => {
    const token = localStorage.getItem('token');
    if (token) {
      navigate('/profile');
    } else {
      window.alert('Please login first.');
    }
  };

  const handleLogoClick = () => {
    navigate('/');
  };

  const handleLanguageChange = (e) => {
    const lng = e.target.value;
    console.log('Switching to language:', lng);
    localStorage.setItem('language', lng);
    i18n.changeLanguage(lng);
  };

  return (
    <header className="app-header">
      <div className="app-logo" onClick={handleLogoClick} style={{ cursor: 'pointer' }}>
        <span role="img" aria-label="book">📖</span>
        <span>{t('platform_name')}</span>
      </div>
      <div className="language-avatar">
        <select className="language-select" onChange={handleLanguageChange} value={i18n.language}>
          <option value="en">{t('language.english')}</option>
          <option value="zh">{t('language.chinese')}</option>
        </select>
        <div className="avatar-circle" onClick={handleAvatarClick} style={{ cursor: 'pointer' }}>👤</div>
      </div>
    </header>
  );
}

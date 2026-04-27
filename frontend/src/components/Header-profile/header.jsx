import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import './Header.css';

export default function Header() {
    const navigate = useNavigate();
    const handleLogoClick = () => {
        navigate('/');
    };
    const handleLogoutClick = () => {
        localStorage.removeItem('userId');
        localStorage.removeItem('token');
        navigate('/');
    }
    const { t, i18n } = useTranslation();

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
                <button className="logout-button" onClick={handleLogoutClick}>Log out</button>
            </div>
        </header>
    );
}

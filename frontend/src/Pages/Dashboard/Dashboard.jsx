import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Button, Card, Tag } from 'antd';
import Header from '../../components/Header/Header.jsx';
import './Dashboard.css';
import { useTranslation } from 'react-i18next';

const Dashboard = () => {
  const navigate = useNavigate();
  const userId = localStorage.getItem('userId');
  const isLoggedIn = !!userId;
  const { t } = useTranslation();

  const requireLogin = (path) => {
    if (isLoggedIn) {
      navigate(path);
    } else {
      window.alert(t('alumni.loginRequired'));
      navigate('/login');
    }
  };

  const featureCards = [
    {
      title: t('dashboard.featureCards.profile.title'),
      label: t('dashboard.featureCards.profile.label'),
      description: t('dashboard.featureCards.profile.description'),
      action: isLoggedIn ? t('dashboard.featureCards.profile.viewAction') : t('dashboard.featureCards.profile.createAction'),
      onClick: () => requireLogin('/profile'),
    },
    {
      title: t('dashboard.featureCards.alumni.title'),
      label: t('dashboard.featureCards.alumni.label'),
      description: t('dashboard.featureCards.alumni.description'),
      action: t('dashboard.featureCards.alumni.action'),
      onClick: () => navigate('/alumni'),
    },
    {
      title: t('dashboard.featureCards.activities.title'),
      label: t('dashboard.featureCards.activities.label'),
      description: t('dashboard.featureCards.activities.description'),
      action: t('dashboard.featureCards.activities.action'),
      onClick: () => navigate('/activities'),
    },
  ];

  return (
    <>
      <Header />
      <main className="dashboard-page">
        <section className="dashboard-hero page-shell">
          <div className="dashboard-hero-copy">
            <Tag color="blue" className="dashboard-tag">{t('dashboard.tag')}</Tag>
            <h1>{t('dashboard.title', { returnObjects: true }).join(' ')}</h1>
            <p>{t('dashboard.subtitle')}</p>
            <div className="dashboard-actions">
              <Button type="primary" size="large" onClick={() => (isLoggedIn ? navigate('/profile') : navigate('/login'))}>
                {isLoggedIn ? t('dashboard.openProfile') : t('dashboard.loginButton')}
              </Button>
              <Button size="large" onClick={() => navigate('/alumni')}>{t('dashboard.exploreAlumni')}</Button>
            </div>
          </div>
          <div className="dashboard-hero-panel surface-card">
            <div className="panel-header">
              <span>{t('dashboard.readiness')}</span>
              <strong>{isLoggedIn ? t('dashboard.inProgress') : t('dashboard.startHere')}</strong>
            </div>
            <div className="readiness-list">
              <div>
                <span className="readiness-dot active" />
                <div>
                  <strong>{t('dashboard.readinessItems.profileTitle')}</strong>
                  <p>{t('dashboard.readinessItems.profileText')}</p>
                </div>
              </div>
              <div>
                <span className="readiness-dot" />
                <div>
                  <strong>{t('dashboard.readinessItems.gapsTitle')}</strong>
                  <p>{t('dashboard.readinessItems.gapsText')}</p>
                </div>
              </div>
              <div>
                <span className="readiness-dot" />
                <div>
                  <strong>{t('dashboard.readinessItems.recommendationsTitle')}</strong>
                  <p>{t('dashboard.readinessItems.recommendationsText')}</p>
                </div>
              </div>
            </div>
          </div>
        </section>

        <section className="dashboard-features page-shell">
          {featureCards.map((card) => (
            <Card key={card.title} className="dashboard-feature-card" bordered={false}>
              <Tag className="feature-label">{card.label}</Tag>
              <h2>{card.title}</h2>
              <p>{card.description}</p>
              <Button type="primary" ghost onClick={card.onClick}>
                {card.action}
              </Button>
            </Card>
          ))}
        </section>
      </main>
    </>
  );
};

export default Dashboard;

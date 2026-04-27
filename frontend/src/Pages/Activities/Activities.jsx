import React, { useState } from 'react';
import './Activities.css';
import Header from '../../components/Header/Header.jsx';
import CourseList from '../../components/CourseList';
import ActivitiesCards from '../../components/ActivitiesCards';
import { Tag } from 'antd';
import { useTranslation } from 'react-i18next';

export default function Activities() {
  const [showRecommended, setShowRecommended] = useState(false);
  const { t } = useTranslation();

  return (
    <div className="activities-container">
      <Header />
      <main className="activities-page page-shell">
        <section className="activities-hero">
          <div>
            <Tag color={showRecommended ? 'blue' : 'default'} className="activities-mode-tag">
              {showRecommended ? t('activity.personalizedView') : t('activity.allOpportunities')}
            </Tag>
            <h1>{t('activity.pageTitle')}</h1>
            <p>{t('activity.pageSubtitle')}</p>
          </div>
        </section>
        <div className="courselist-wrapper">
          <CourseList
            showRecommended={showRecommended}
            setShowRecommended={setShowRecommended}
          />
        </div>
        <div className="activities-wrapper">
          <ActivitiesCards
            showRecommended={showRecommended}
          />
        </div>
      </main>
    </div>
  );
}

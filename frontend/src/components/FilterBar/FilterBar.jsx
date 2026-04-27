import React from 'react';
import './FilterBar.css';
import { useTranslation } from 'react-i18next';
import { Button, Select } from 'antd';

export default function FilterBar({
  skillOptions,
  degreeOptions,
  selectedSkill,
  setSelectedSkill,
  selectedDegree,
  setSelectedDegree,
  isRecommending,
  toggleRecommendMode,
}) {
  const { t } = useTranslation();
  return (
    <div className="filter-row">
      <div className="filter-block">
        <label className="filter-label">{t('alumni.skill')}</label>
        <Select
          className="filter-select"
          value={selectedSkill}
          onChange={setSelectedSkill}
          options={skillOptions.map((opt) => ({ value: opt, label: opt }))}
        />
      </div>

      <div className="filter-block">
        <label className="filter-label">{t('alumni.degree')}</label>
        <Select
          className="filter-select"
          value={selectedDegree}
          onChange={setSelectedDegree}
          options={degreeOptions.map((opt) => ({ value: opt, label: opt }))}
        />
      </div>

      <div className="filter-block">
        <label className="filter-label">&nbsp;</label>
        <Button
          type={isRecommending ? 'primary' : 'default'}
          className={`recommend-button ${isRecommending ? 'active' : ''}`}
          onClick={toggleRecommendMode}
        >
          {isRecommending ? t('alumni.cancelRecommend') : t('alumni.recommend')}
        </Button>
      </div>
    </div>
  );
}

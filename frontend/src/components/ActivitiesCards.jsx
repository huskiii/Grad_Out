import React, { useEffect, useState } from 'react';
import { Alert, Card, Button, Row, Col, Empty, Spin, Tooltip, Pagination } from 'antd';
import { activityAPI, recommenderAPI } from '../services/api';
import './ActivitiesCards.css';
import { useTranslation } from 'react-i18next';

export default function ActivitiesCards({ showRecommended }) {
  const [acts, setActs] = useState([]);
  const [loading, setLoading] = useState(false);
  const [currentPage, setCurrentPage] = useState(1);
  const [pageSize, setPageSize] = useState(3);
  const [error, setError] = useState(null);
  const { t } = useTranslation();

  useEffect(() => {
    setLoading(true);
    setError(null);
    setCurrentPage(1);

    const fetcher = showRecommended
      ? recommenderAPI.getRecommendedActivities()
      : activityAPI.getAllActivities();

    fetcher
      .then(res => {
        const items = Array.isArray(res.data.items)
          ? res.data.items
          : Array.isArray(res.data)
            ? res.data
            : [];

        setActs(items);
      })
      .catch(err => {
        if (!(showRecommended && err?.response?.status === 404)) {
          console.error('loading activity failed', err);
          setError(t('activity.activityLoadError'));
        } else {
          console.error(err);
        }
      })
      .finally(() => {
        setLoading(false);
      });
  }, [showRecommended]);

  const startIndex = (currentPage - 1) * pageSize;
  const endIndex = startIndex + pageSize;
  const currentPageData = acts.slice(startIndex, endIndex);

  return (
    <div className="activities-cards-container">
      <h2 className="activities-title">{t('activity.title')}</h2>
      {error ? (
        <Alert type="error" showIcon message={error} />
      ) : loading ? (
        <div className="activities-loading"><Spin size="large" /></div>
      ) : acts.length === 0 ? (
        <div className="activities-empty">
          <Empty description={t('activity.activityEmpty')} />
        </div>
      ) : (
        <>
          <Row gutter={[16, 16]}>
            {currentPageData.map(item => (
              <Col xs={24} sm={12} md={8} key={item.id}>
                <Card
                  className="activity-card"
                  style={{ height: '100%' }}
                  title={
                    <Tooltip title={item.title}>
                      <div className="activity-card-title">{item.title}</div>
                    </Tooltip>
                  }
                  extra={<strong>{item.type}</strong>}
                >
                  <Tooltip title={item.description}>
                    <div className="activity-desc">{item.description}</div>
                  </Tooltip>
                  <Button
                    type="primary"
                    className="activity-button"
                    onClick={() => window.open(item.url, '_blank')}
                  >
                    {t('activity.detail')}
                  </Button>
                </Card>
              </Col>
            ))}
          </Row>
          <div style={{ marginTop: '1rem', display: 'flex', justifyContent: 'flex-end' }}>
            <Pagination
              current={currentPage}
              pageSize={pageSize}
              total={acts.length}
              showSizeChanger
              pageSizeOptions={['3', '6', '9', '12']}
              onChange={(page, size) => {
                setCurrentPage(page);
                setPageSize(size);
              }}
            />
          </div>
        </>
      )}
    </div>
  );
}

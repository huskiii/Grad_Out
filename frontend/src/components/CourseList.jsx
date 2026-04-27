import React, { useEffect, useState } from 'react';
import { Alert, Button, Empty, Spin, Table, message } from 'antd';
import { courseAPI, recommenderAPI, profileAPI } from '../services/api';
import SearchBar from './SearchBar';
import { useTranslation } from 'react-i18next';
import { useNavigate } from 'react-router-dom';

const columns = [
  { titleKey: 'activity.courseColumns.code', dataIndex: 'code', key: 'code' },
  { titleKey: 'activity.courseColumns.name', dataIndex: 'name', key: 'name' },
  { titleKey: 'activity.courseColumns.uoc', dataIndex: 'uoc', key: 'uoc' },
  { titleKey: 'activity.courseColumns.faculty', dataIndex: 'faculty', key: 'faculty' },
  { titleKey: 'activity.courseColumns.level', dataIndex: 'level', key: 'level' },
  { titleKey: 'activity.courseColumns.terms', dataIndex: 'terms', key: 'terms' },
  { titleKey: 'activity.courseColumns.delivery', dataIndex: 'delivery', key: 'delivery' },
  { titleKey: 'activity.courseColumns.prerequisites', dataIndex: 'prerequisites', key: 'prerequisites' },
  { titleKey: 'activity.courseColumns.overview', dataIndex: 'overview', key: 'overview' },
];

export default function CourseList({ showRecommended, setShowRecommended }) {
  const [courses, setCourses] = useState([]);
  const [loading, setLoading] = useState(false);
  const [currentPage, setCurrentPage] = useState(1);
  const [pageSize, setPageSize] = useState(3);
  const [total, setTotal] = useState(0);
  const [searchQuery, setSearchQuery] = useState('');
  const [error, setError] = useState(null);
  const { t } = useTranslation();
  const navigate = useNavigate();

  const checkProfileAndFetchCourses = async (query = searchQuery, page = currentPage, size = pageSize) => {
    if (showRecommended) {
      // Check if user has profile before fetching recommendations
      try {
        await profileAPI.checkProfileExists();
      } catch (error) {
        if (error.response?.status === 404) {
          alert(t('activity.profileRequired'));
          navigate('/profile');
          return;
        }
      }
    }

    setLoading(true);
    setError(null);

    const fetcher = showRecommended
      ? recommenderAPI.getRecommendedCourses({ search: query, page, size })
      : courseAPI.getAllCourses({ search: query, page, size });

    fetcher
      .then((res) => {
        setCourses(res.data.items || []);
        setTotal(res.data.total || 0);
      })
      .catch((err) => {
        console.error(err);
        setError(t('activity.courseLoadError'));
        message.error('load failed');
      })
      .finally(() => setLoading(false));
  };

  const fetchCourses = (query = searchQuery, page = currentPage, size = pageSize) => {
    checkProfileAndFetchCourses(query, page, size);
  };

  // load courses and recommend courses
  useEffect(() => {
    setCurrentPage(1);
    fetchCourses(searchQuery, 1, pageSize);
  }, [showRecommended]);

  return (
    <div className="course-list-container">
      <div className="course-list-header">
        <div>
          <h2 className="course-list-title">{t('activity.courseListTitle')}</h2>
          <p>{t('activity.courseDescription')}</p>
        </div>
        <div className="course-search-actions">
          <SearchBar onSearch={(query) => {
            setSearchQuery(query);
            setCurrentPage(1);
            fetchCourses(query, 1, pageSize);
          }} />
          <Button
            type="default"
            onClick={() => {
              const token = localStorage.getItem('token');
              if (!token) {
                alert(t('alumni.loginRequired'));
                window.location.href = '/login';
                return;
              }
              setShowRecommended((prev) => !prev);
            }}
          >
            {showRecommended ? t('activity.all') : t('activity.recommend')}
          </Button>
        </div>
      </div>
      {error ? (
        <Alert type="error" showIcon message={error} />
      ) : loading ? (
        <div className="course-loading"><Spin size="large" /></div>
      ) : (
        <Table
          columns={columns.map(({ titleKey, ...column }) => ({
            ...column,
            title: t(titleKey),
          }))}
          dataSource={courses}
          rowKey="id"
          locale={{ emptyText: <Empty description={t('activity.courseEmpty')} /> }}
          pagination={{
            current: currentPage,
            pageSize: pageSize,
            total: total,
            showSizeChanger: true,
            pageSizeOptions: ['3', '5', '10'],
            onChange: (page, size) => {
              setCurrentPage(page);
              setPageSize(size);
              fetchCourses(searchQuery, page, size);
            }
          }}
          scroll={{ x: 'max-content' }}
          tableLayout="fixed"
          style={{ width: '100%' }}
        />
      )}
    </div>
  );
}

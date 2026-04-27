import React, { useState, useEffect } from 'react';
import AlumniCard from '../../components/AlumniCard/AlumniCard.jsx';
import FilterBar from '../../components/FilterBar/FilterBar.jsx';
import Header from '../../components/Header/Header.jsx';
import './Alumni.css';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Alert, Button, Empty, Input, Pagination, Spin, Tag } from 'antd';


const CARDS_PER_PAGE = 12;

export default function AlumnisPage() {
  const [alumniCards, setAlumniCards] = useState([]);
  const [recommendedAlumni, setRecommendedAlumni] = useState([]);
  const [selectedSkill, setSelectedSkill] = useState('All');
  const [selectedDegree, setSelectedDegree] = useState('All');
  const [skillOptions, setSkillOptions] = useState(['All']);
  const [degreeOptions, setDegreeOptions] = useState(['All']);
  const [currentPage, setCurrentPage] = useState(1);
  const [isRecommending, setIsRecommending] = useState(false);
  const [error, setError] = useState(null);
  const [loading, setLoading] = useState(false);
  const [searchKeyword, setSearchKeyword] = useState('');
  const [confirmedKeyword, setConfirmedKeyword] = useState('');
  const [totalPages, setTotalPages] = useState(1);
  const navigate = useNavigate();
  const { t } = useTranslation();

  const handle401 = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('userId');
    alert('Session expired. Please login again.');
    navigate('/login');
  };

  const parseError = async (res) => {
    try {
      const data = await res.json();
      return data.detail || res.statusText;
    } catch {
      return res.statusText || 'Unknown error';
    }
  };

  const fetchOptions = async () => {
    const token = localStorage.getItem('token');

    const skillURL = isRecommending
      ? 'http://localhost:8000/api/testimonial/recommend_alumni_skills'
      : 'http://localhost:8000/api/testimonial/skills';
    const degreeURL = isRecommending
      ? 'http://localhost:8000/api/testimonial/recommend_alumni_degree'
      : 'http://localhost:8000/api/testimonial/degree';

    try {
      const skillRes = await fetch(skillURL, {
        headers: isRecommending ? { Authorization: `Bearer ${token}` } : {},
      });
      const degreeRes = await fetch(degreeURL, {
        headers: isRecommending ? { Authorization: `Bearer ${token}` } : {},
      });

      if (skillRes.status === 401 || degreeRes.status === 401) return handle401();

      const skillsData = await skillRes.json();
      const degreesData = await degreeRes.json();

      setSkillOptions(['All', ...skillsData.map((s) => s.name || s)]);
      setDegreeOptions(['All', ...degreesData.map((d) => d.name || d)]);
    } catch (err) {
      console.error('Failed to fetch skill or degree options:', err);
    }
  };

  const fetchAlumni = async () => {
    setLoading(true);
    try {
      const params = new URLSearchParams();
      if (selectedSkill !== 'All') params.append('skill', selectedSkill);
      if (selectedDegree !== 'All') params.append('degree', selectedDegree);
      if (confirmedKeyword) params.append('search', confirmedKeyword);
      params.append('page', currentPage);
      params.append('size', CARDS_PER_PAGE);

      const res = await fetch(`http://localhost:8000/api/testimonial/testimonials?${params}`);
      if (!res.ok) {
        const msg = await parseError(res);
        throw new Error(msg);
      }

      const data = await res.json();
      setAlumniCards(
        data.items.map((a) => ({
          name: a.name,
          text: a.testimonial,
          degree: a.degree || 'Unknown',
          career: a.career || 'Unknown',
          photo_path: a.photo_path,
          skills: a.skills?.map((s) => s.name) || [],
        }))
      );
      setTotalPages(data.pages);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const fetchRecommended = async () => {
    const token = localStorage.getItem('token');
    const userId = localStorage.getItem('userId');
    if (!token || !userId) {
      alert(t('alumni.loginRequired'));
      navigate('/login');
      return;
    }

    // Check if user has profile before fetching recommendations
    setLoading(true);
    try {
      const profileRes = await fetch('http://localhost:8000/api/profile/view', {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      if (profileRes.status === 404) {
        alert(t('alumni.profileRequired'));
        navigate('/profile');
        return;
      }
    } catch (err) {
      console.error('Failed to check profile:', err);
    }

    try {
      const params = new URLSearchParams();
      params.append('user_id', userId);
      if (selectedSkill !== 'All') params.append('skill', selectedSkill);
      if (selectedDegree !== 'All') params.append('degree', selectedDegree);
      if (confirmedKeyword) params.append('search', confirmedKeyword);
      params.append('page', currentPage);
      params.append('size', CARDS_PER_PAGE);


      const res = await fetch(`http://localhost:8000/api/testimonial/recommendTestiomonial?${params}`, {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      if (res.status === 401) return handle401();
      if (!res.ok) {
        const msg = await parseError(res);
        throw new Error(msg);
      }

      const data = await res.json();
      setRecommendedAlumni(
        data.items.map((a) => ({
          name: a.name,
          text: a.testimonial,
          degree: a.degree,
          career: a.career,
          photo_path: a.photo_path,
          skills: a.skills?.map((s) => s.name) || [],
          score: a.score,
        }))
      );
      setTotalPages(data.pages);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchOptions();
  }, [isRecommending]);

  useEffect(() => {
    setError(null); // delete previous error
    if (isRecommending) {
      fetchRecommended();
    } else {
      fetchAlumni();
    }
  }, [selectedSkill, selectedDegree, confirmedKeyword, currentPage, isRecommending]);

  const handleSearch = () => {
    setConfirmedKeyword(searchKeyword.trim());
    setCurrentPage(1);
  };

  const displayedCards = isRecommending ? recommendedAlumni : alumniCards;

  return (
    <div className="app-container">
      <Header />
      <main className="app-main">
        <section className="alumni-hero">
          <div>
            <Tag color="blue" className="alumni-mode-tag">
              {isRecommending ? t('alumni.recommendMode') : t('alumni.directoryMode')}
            </Tag>
            <h1 className="app-title">{t('alumni.title')}</h1>
            <p>{t('alumni.subtitle')}</p>
          </div>
          <Input.Search
            value={searchKeyword}
            onChange={(e) => setSearchKeyword(e.target.value)}
            onSearch={handleSearch}
            className="alumni-search"
            placeholder={t('alumni.searchPlaceholder')}
            enterButton={t('alumni.searchButton')}
            allowClear
            size="large"
          />
        </section>

        <FilterBar
          skillOptions={skillOptions}
          degreeOptions={degreeOptions}
          selectedSkill={selectedSkill}
          setSelectedSkill={(val) => {
            setSelectedSkill(val);
            setCurrentPage(1);
          }}
          selectedDegree={selectedDegree}
          setSelectedDegree={(val) => {
            setSelectedDegree(val);
            setCurrentPage(1);
          }}
          isRecommending={isRecommending}
          toggleRecommendMode={() => {
            setIsRecommending((prev) => !prev);
            setCurrentPage(1);
            setConfirmedKeyword('');
            setSearchKeyword('');
          }}
        />

        {error ? (
          <Alert type="error" showIcon message={t('alumni.loadError')} description={error} />
        ) : loading ? (
          <div className="alumni-loading">
            <Spin size="large" />
          </div>
        ) : (
          <>
            {displayedCards.length === 0 ? (
              <div className="alumni-empty">
                <Empty description={t('alumni.empty')} />
              </div>
            ) : (
              <div className="card-container">
                {displayedCards.map((alum, idx) => (
                  <AlumniCard
                    key={`${alum.name}-${idx}`}
                    name={alum.name}
                    testimonial={alum.text}
                    degree={alum.degree}
                    career={alum.career}
                    photo_path={alum.photo_path}
                    score={isRecommending ? alum.score : undefined}
                  />
                ))}
              </div>
            )}

            {totalPages > 1 && (
              <div className="alumni-pagination">
                <Button disabled={currentPage === 1} onClick={() => setCurrentPage((p) => p - 1)}>
                  {t('alumni.prev')}
                </Button>
                <Pagination
                  current={currentPage}
                  total={totalPages}
                  pageSize={1}
                  showSizeChanger={false}
                  onChange={setCurrentPage}
                />
                <Button disabled={currentPage === totalPages} onClick={() => setCurrentPage((p) => p + 1)}>
                  {t('alumni.next')}
                </Button>
              </div>
            )}
          </>
        )}
      </main>
    </div>
  );
}

import React, { useState } from 'react';
import './AlumniCard.css';
import { useTranslation } from 'react-i18next';

export default function AlumniCard({ name, testimonial, photo_path, degree, career, score }) {
  const [showModal, setShowModal] = useState(false);
  const { t } = useTranslation();

  return (
    <>
      <div className="alumni-card" onClick={() => setShowModal(true)}>
        <div className="alumni-image-box">
          {photo_path ? (
            <img
              src={photo_path.startsWith('http') ? photo_path : `http://localhost:8000/${photo_path.replace(/^\/+/, '')}`}
              alt="alumni"
              className="alumni-image"
            />
          ) : (
            <span className="alumni-image" role="img" aria-label="image">👤</span>
          )}
        </div>

        <div className="alumni-name">{name}</div>
        {score !== undefined && (
          <div className="alumni-score">{t('alumni.similarityScore', { score })}</div>
        )}
        <div className="alumni-subtext">
          <div>{degree}</div>
          <div>{career}</div>
        </div>
        <div className="alumni-text ellipsis-multiline">{testimonial}</div>
      </div>

      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <h2>{name}</h2>
            <p><strong>{t('profile.degree')}:</strong> {degree}</p>
            <p><strong>{t('profile.career')}:</strong> {career}</p>
            <p>{testimonial}</p>
            <button onClick={() => setShowModal(false)}>{t('alumni.close')}</button>
          </div>
        </div>
      )}
    </>
  );
}

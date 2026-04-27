import React from 'react';
import './Modal.css';

export default function Modal({ onClose, name, text }) {
  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={e => e.stopPropagation()}>
        <h2>{name}</h2>
        <p>{text}</p>
        <button onClick={onClose} className="close-button">Close</button>
      </div>
    </div>
  );
}

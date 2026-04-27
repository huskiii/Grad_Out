import axios from 'axios';

// set up base url
const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use(
  config => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  error => Promise.reject(error)
);

// token expired,log out
api.interceptors.response.use(
  response => response,
  error => {
    if (error.response?.status === 401) {
      console.warn('Token expired or invalid, logging out...');
      localStorage.removeItem('token');
      localStorage.removeItem('userId');
      alert('Session expired. Please login again.');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);


// Profile API
export const profileAPI = {
  // createprofile
  createProfile: (userId, formData) => {

    const data = new FormData();
    data.append('program_of_study', String(formData.programOfStudy || ''));
    // career_interest_id: required
    if (formData.career_interest_id) {
      data.append('career_interest_id', formData.career_interest_id);
    } else {
      // if no career_interest_id, use default value or throw error
      console.error('career_interest_id is required for create profile');
      throw new Error('career_interest_id is required');
    }
    if (formData.workExperiences && formData.workExperiences.trim() !== '') {
      data.append('work_experiences', formData.workExperiences);
    }
    if (formData.certifications && formData.certifications.trim() !== '') {
      data.append('certification', formData.certifications);
    }
    // soft_skills: required, even if empty
    if (formData.softSkills && formData.softSkills.length > 0) {
      formData.softSkills.forEach(skill => {
        data.append('soft_skills', skill);
      });
    }
    // don't send empty soft_skills, let backend use default value

    // technical_skill_ids: required, even if empty
    console.log('=== API send Technical Skills data ===');
    console.log('formData.technical_skill_ids:', formData.technical_skill_ids);
    if (formData.technical_skill_ids && formData.technical_skill_ids.length > 0) {
      console.log('send technical_skill_ids to backend:', formData.technical_skill_ids);
      formData.technical_skill_ids.forEach(id => {
        data.append('technical_skill_ids', id);
      });
    } else {
      console.log('technical_skill_ids is null, send null to backend');
      data.append('technical_skill_ids', '');
    }
    // campus_activity_ids: only send when have value, same as work_experiences
    console.log('=== API send Campus Activity data ===');
    console.log('formData.campus_activity_ids:', formData.campus_activity_ids);
    if (formData.campus_activity_ids && formData.campus_activity_ids.length > 0) {
      console.log('send campus_activity_ids to backend:', formData.campus_activity_ids);
      formData.campus_activity_ids.forEach(id => {
        data.append('campus_activity_ids', id);
      });
    } else {
      console.log('campus_activity_ids is null, send -1 to backend');
      data.append('campus_activity_ids', -1);
    }
    if (formData.avatar) {
      data.append('avatar', formData.avatar);
    }
    // debug: print FormData content
    console.log('=== FormData all content ===');
    for (let [key, value] of data.entries()) {
      console.log(`createProfile - ${key}: ${value}`);
    }
    console.log('=== FormData finished ===');
    return api.post(`/profile/create`, data, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },

  // get profile
  getProfile: (userId) => {
    const token = localStorage.getItem('token');
    return api.get(`/profile/view`);
  },
  // check if profile exists
  checkProfileExists: () => {
    return api.get(`/profile/view`);
  },

  // update profile
  updateProfile: (userId, formData) => {

    const data = new FormData();
    data.append('program_of_study', String(formData.programOfStudy || ''));
    if (formData.career_interest_id) {
      data.append('career_interest_id', formData.career_interest_id);
    }
    if (formData.workExperiences && formData.workExperiences.trim() !== '') {
      data.append('work_experiences', formData.workExperiences);
    }
    if (formData.certifications && formData.certifications.trim() !== '') {
      data.append('certification', formData.certifications);
    }
    if (formData.softSkills && formData.softSkills.length > 0) {
      formData.softSkills
        .filter(skill => skill && skill.trim() !== '')
        .forEach(skill => {
          data.append('soft_skills', skill);
        });
    }
    console.log('=== API send update data of Technical Skills  ===');
    console.log('formData.technical_skill_ids:', formData.technical_skill_ids);
    if (formData.technical_skill_ids && formData.technical_skill_ids.length > 0) {
      const validIds = formData.technical_skill_ids.filter(id => id !== null && id !== undefined && id !== '');
      console.log('filter technical_skill_ids:', validIds);
      validIds.forEach(id => {
        data.append('technical_skill_ids', id);
      });
    } else {
      console.log('technical_skill_ids is null, send empty string to backend');
      data.append('technical_skill_ids', '');
    }
    // campus_activity_ids: only send when have value, same as work_experiences
    console.log('=== API send updated data of Campus Activity  ===');
    console.log('formData.campus_activity_ids:', formData.campus_activity_ids);
    if (formData.campus_activity_ids && formData.campus_activity_ids.length > 0) {
      const validIds = formData.campus_activity_ids.filter(id => id !== null && id !== undefined && id !== '');
      console.log('filter campus_activity_ids:', validIds);
      validIds.forEach(id => {
        data.append('campus_activity_ids', id);
      });
    } else {
      console.log('campus_activity_ids is null,send -1 to backend');
      data.append('campus_activity_ids', -1);
    }
    if (formData.avatar) {
      data.append('avatar', formData.avatar);
    }
    console.log('=== FormData update content ===');
    for (let [key, value] of data.entries()) {
      console.log(`updateProfile - ${key}: ${value}`);
    }
    console.log('=== FormData finish ===');
    return api.put(`/profile/edit`, data, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },


  // get all career interests
  getAllCareerInterests: () => {
    return api.get('/profile/career_interest');
  },
  getTechnicalSkillsByCareerInterestId: (career_interest_id) => {
    return api.get(`/profile/${career_interest_id}/technical_skills`);
  },
};

// recommender API
export const recommenderAPI = {
  // get recommended activities
  getRecommendedActivities: () => {
    return api.get('/activity/recommendActivity');
  },
  // get the first recommended activity
  getFirstRecommendedActivity: () => {
    return api.get('/activity/first_recommend_activity');
  },
  // get recommended course
  getRecommendedCourses: ({ search = '', page = 1, size = 3 }) => {
    return api.get('/course/recommendCourse', {
      params: { search, page, size }
    });
  },
  // get the first recommended testimonial
  getFirstRecommendedTestimonials: () => {
    return api.get(`/testimonial/first_recommend_alumni`);
  }
};

// activity API
export const activityAPI = {
  // get all activities
  getAllActivities: () => api.get('/profile/activity'),
};

export const courseAPI = {
  getAllCourses: ({ search = '', page = 1, size = 5 }) =>
    api.get('/course/course', {
      params: { search, page, size },
    }),
};

export const skillAPI = {
  getSkillGaps: (userId) => {
    const token = localStorage.getItem('token');
    return api.get(`/profile/skill_gaps`, { // remove userId parms
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
  },
}

export default api; 
import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { InputLabel, FormControl, InputBase, Select, MenuItem, CircularProgress, Box } from '@mui/material';
import { styled } from '@mui/material/styles';
import './Profile.css';
import defaultAvatar from './default.jpg';
import Header from '../../components/Header-profile/header';
import { profileAPI, recommenderAPI, activityAPI, skillAPI } from '../../services/api';
import { useTranslation } from 'react-i18next';


// Styled component definitions
const BootstrapInput = styled(InputBase)(({ theme, error }) => ({
  '& .MuiInputBase-input': {
    borderRadius: 4,
    position: 'relative',
    backgroundColor: '#F3F6F9',
    border: '1px solid',
    borderColor: error ? '#d32f2f' : '#E0E3E7',
    fontSize: 14,
    width: '100%',
    padding: '10px 10px',
    transition: theme.transitions.create([
      'border-color',
      'background-color',
      'box-shadow',
    ]),
    fontFamily: [
      '-apple-system',
      'BlinkMacSystemFont',
      '"Segoe UI"',
      'Roboto',
      '"Helvetica Neue"',
      'Arial',
      'sans-serif',
      '"Apple Color Emoji"',
      '"Segoe UI Emoji"',
      '"Segoe UI Symbol"',
    ].join(','),
    '&:focus': {
      outline: 'none',
      borderColor: error ? '#d32f2f' : '#1976d2',
      boxShadow: 'none',
    },
    '&:disabled': {
      backgroundColor: '#E6E0E9',
      color: 'black',

    },
    ...theme.applyStyles('dark', {
      backgroundColor: '#1A2027',
      borderColor: '#2D3843',
    }),
  },
  '& .MuiInputLabel-root': {
    fontSize: '12px',
    color: 'black',
    '&.Mui-focused': {
      color: error ? '#d32f2f' : '#1976d2',
    },
    '&.Mui-disabled': {
      color: 'black',
      textAlign: 'center',
    },
  },
}));


const InputField = ({ label, field, placeholder, isEditing, formData, handleInputChange, error, required = false }) => (
  <FormControl variant="outlined" error={!!error} fullWidth>
    <InputLabel>
      {label} {required && <span className="required-star">*</span>}
    </InputLabel>
    <BootstrapInput
      placeholder={placeholder || "Input"}
      id={field}
      disabled={!isEditing}
      value={formData[field] || ''}
      onChange={(e) => handleInputChange(field, e.target.value)}
      error={!!error}
      label={`${label} ${required ? '*' : ''}`}
    />
    {error && isEditing && (
      <div className="input-error">
        {error}
      </div>
    )}
  </FormControl>
);


const SkillsSelectField = ({ label, field, isEditing, formData, handleInputChange, error, required = true, skillsList }) => {
  const selectedSkills = Array.isArray(formData[field]) ? formData[field] : [];

  const handleSkillChange = (event) => {
    const value = event.target.value;
    handleInputChange(field, typeof value === 'string' ? value.split(',') : value);
  };

  return (
    <FormControl variant="outlined" error={!!error} fullWidth>
      <InputLabel>
        {label} {required && <span className="required-star">*</span>}
      </InputLabel>
      <Select
        className="skills-select"
        multiple
        value={selectedSkills}
        onChange={handleSkillChange}
        disabled={!isEditing}
        input={<BootstrapInput />}
        renderValue={(selected) => selected.join(', ')}
      >
        {skillsList.map((skill) => (
          <MenuItem key={skill} value={skill} sx={{ fontSize: '12px' }}>
            {skill}
          </MenuItem>
        ))}
      </Select>
      {error && isEditing && (
        <div style={{
          color: 'red',
          fontSize: '12px',
          marginTop: '4px',
          marginLeft: '14px'
        }}>
          {error}
        </div>
      )}
    </FormControl>
  );
};


const SkillsSelectField2 = ({ label, field, isEditing, formData, handleInputChange, error, required = true, skillsList }) => {
  const selectedSkills = Array.isArray(formData[field]) ? formData[field] : [];

  const handleSkillChange = (event) => {
    const value = event.target.value;
    handleInputChange(field, typeof value === 'string' ? value.split(',') : value);
  };

  return (
    <FormControl variant="outlined" error={!!error} fullWidth>
      <InputLabel>
        {label} {required && <span className="required-star">*</span>}
      </InputLabel>
      <Select
        className="skills-select2"
        multiple
        value={selectedSkills}
        onChange={handleSkillChange}
        disabled={!isEditing}
        input={<BootstrapInput />}
        renderValue={(selected) => selected.join(', ')}
      >
        {skillsList.map((skill) => (
          <MenuItem key={skill} value={skill} sx={{ fontSize: '12px' }}>
            {skill}
          </MenuItem>
        ))}
      </Select>
      {error && isEditing && (
        <div style={{
          color: 'red',
          fontSize: '12px',
          marginTop: '4px',
          marginLeft: '14px'
        }}>
          {error}
        </div>
      )}
    </FormControl>
  );
};


const CareerSelectField = ({ label, field, isEditing, formData, handleInputChange, error, required = false, options }) => (
  <FormControl variant="outlined" error={!!error} fullWidth>
    <InputLabel>
      {label} {required && <span className="required-star">*</span>}
    </InputLabel>
    <Select
      className="career-select"
      value={formData[field] || ''}
      onChange={e => handleInputChange(field, e.target.value)}
      disabled={!isEditing}
      input={<BootstrapInput />}
    >
      {options.map(option => (
        <MenuItem key={option} value={option} sx={{ fontSize: '12px' }}>
          {option}
        </MenuItem>
      ))}
    </Select>
    {error && isEditing && (
      <div style={{
        color: 'red',
        fontSize: '12px',
        marginTop: '4px',
        marginLeft: '14px'
      }}>
        {error}
      </div>
    )}
  </FormControl>
);

const ActivitiesSelectField = ({ label, field, isEditing, formData, handleInputChange, error, required = false, options }) => {
  const selectedActivities = Array.isArray(formData[field]) ? formData[field] : [];

  const handleActivityChange = (event) => {
    const value = event.target.value;
    handleInputChange(field, typeof value === 'string' ? value.split(',') : value);
  };

  return (
    <FormControl variant="outlined" error={!!error} fullWidth>
      <InputLabel>
        {label} {required && <span className="required-star">*</span>}
      </InputLabel>
      <Select
        className="activities-select"
        multiple
        value={selectedActivities}
        onChange={handleActivityChange}
        disabled={!isEditing}
        input={<BootstrapInput />}
        renderValue={(selected) => selected.join(', ')}
      >
        {options.map((activity) => (
          <MenuItem key={activity.id} value={activity.title} sx={{ fontSize: '12px' }}>
            {activity.title}
          </MenuItem>
        ))}
      </Select>
      {error && isEditing && (
        <div style={{
          color: 'red',
          fontSize: '12px',
          marginTop: '4px',
          marginLeft: '14px'
        }}>
          {error}
        </div>
      )}
    </FormControl>
  );
};


const ProfilePage = () => {
  const navigate = useNavigate();
  const [isEditing, setIsEditing] = useState(false);
  const [errors, setErrors] = useState({});
  const [loading, setLoading] = useState(false);
  const [technicalSkillsReset, setTechnicalSkillsReset] = useState(false);
  const userId = Number(localStorage.getItem('userId'));
  const token = localStorage.getItem('token');
  const { t } = useTranslation();

  const [profileData, setProfileData] = useState({
    programOfStudy: '',
    careerInterests: '', // name only
    softSkills: [],
    technicalSkills: [], // name only
    workExperiences: '',
    certifications: '',
    campusActivities: []
  });
  const [formData, setFormData] = useState(profileData);
  const [avatar, setAvatar] = useState(null);
  const [avatarUrl, setAvatarUrl] = useState('');
  const [recommendedActivity, setRecommendedActivity] = useState(null);
  const [recommendedTestimonial, setRecommendedTestimonial] = useState(null);
  const [activities, setActivities] = useState([]); // [{id, title, description}]
  const [careerInterestsList, setCareerInterestsList] = useState([]); // [{id, name}]
  const [technicalSkillsOptions, setTechnicalSkillsOptions] = useState([]); // [{id, name}]
  const [skillGaps, setSkillGaps] = useState([]); // [{id, name}]

  const mockCommonSkills = [
    'Communication', 'Leadership', 'Problem Solving', 'Teamwork', 'Project Management', 'Agile', 'Scrum', 'Time Management', 'Critical Thinking', 'Creativity', 'Adaptability', 'Collaboration', 'Presentation', 'Negotiation', 'Conflict Resolution'
  ];


  // 1. get careerInterestsList
  useEffect(() => {
    const fetchCareerInterests = async () => {
      try {
        const res = await profileAPI.getAllCareerInterests();
        setCareerInterestsList(res.data || []);
        console.log('-------Fetch career interests successfully-------')
      } catch (e) {
        console.error('Failed to fetch career interests', e);
      }
    };
    fetchCareerInterests();
  }, []);

  // 2. get profile(depend on careerInterestsList), and map career interest id->name
  useEffect(() => {
    if (!careerInterestsList.length) return;
    const fetchProfile = async () => {
      setLoading(true);
      try {
        const response = await profileAPI.getProfile(userId);
        if (response.data) {
          const profile = response.data;
          console.log('Raw profile data from backend:', profile);
          console.log('Raw soft_skills from backend:', profile.soft_skills);
          console.log('Raw technical_skill from backend:', profile.technical_skill);

          // career interest id -> name
          const ciObj = careerInterestsList.find(ci => ci.id === profile.career_interest_id);
          const careerInterestName = ciObj ? ciObj.name : '';
          // soft skills
          const softSkills = (profile.soft_skills || []).map(skill => skill.name);
          // technical skills
          const techSkills = (profile.technical_skill || []).map(skill => skill.name);
          // campus activities
          const campusActivities = (profile.campus_activity || []).map(act => act.title);
          const formattedData = {
            programOfStudy: profile.program_of_study || '',
            careerInterests: careerInterestName,
            careerInterestId: profile.career_interest_id, // add id to formData
            softSkills: softSkills,
            technicalSkills: techSkills,
            workExperiences: profile.work_experiences || '',
            certifications: profile.certification || '',
            campusActivities: campusActivities
          };
          setProfileData(formattedData);
          setFormData(formattedData);
          if (profile.avatar_path) {
            let url = profile.avatar_path.startsWith('/')
              ? `http://localhost:8000${profile.avatar_path}`
              : `http://localhost:8000/${profile.avatar_path}`;
            setAvatarUrl(`${url}?t=${Date.now()}`);
          }
          // get technicalSkillsOptions and map id->name
          if (ciObj) {
            const res2 = await profileAPI.getTechnicalSkillsByCareerInterestId(ciObj.id);
            setTechnicalSkillsOptions(res2.data || []);
          } else {
            setTechnicalSkillsOptions([]);
          }
        }
      } catch (error) {
        const status = error.response?.status;
        if (status === 404 || status === 500) {
          console.log('Profile not found - setting default empty state...');

          // don't create profile immediately, set default empty state
          const defaultFormData = {
            programOfStudy: '',
            careerInterests: '',
            careerInterestId: null,
            workExperiences: '',
            certifications: '',
            softSkills: [],
            technicalSkills: [],
            campusActivities: [],
            avatar: null,
          };

          setProfileData(defaultFormData);
          setFormData(defaultFormData);
        } else {
          console.error('Failed to fetch profile:', error);
        }
      } finally {
        setLoading(false);
      }
    };
    fetchProfile();
  }, [careerInterestsList]);

  // 3. when edit, switch career interest, get technicalSkillsOptions dynamically
  useEffect(() => {
    // only get technicalSkillsOptions when editing
    if (!isEditing) return;
    const selectedCareer = careerInterestsList.find(ci => ci.name === formData.careerInterests);
    if (selectedCareer) {
      console.log(`Loading technical skills for career interest: ${selectedCareer.name}`);
      profileAPI.getTechnicalSkillsByCareerInterestId(selectedCareer.id)
        .then(res => setTechnicalSkillsOptions(res.data || []))
        .catch(() => setTechnicalSkillsOptions([]));
    } else {
      setTechnicalSkillsOptions([]);
    }
  }, [formData.careerInterests, careerInterestsList, isEditing]);

  // 3.5. when career interest change, update technical skills options(also update when not editing)
  useEffect(() => {
    const selectedCareer = careerInterestsList.find(ci => ci.name === profileData.careerInterests);
    if (selectedCareer) {
      console.log(`Loading technical skills for profile career interest: ${selectedCareer.name}`);
      profileAPI.getTechnicalSkillsByCareerInterestId(selectedCareer.id)
        .then(res => setTechnicalSkillsOptions(res.data || []))
        .catch(() => setTechnicalSkillsOptions([]));
    } else {
      setTechnicalSkillsOptions([]);
    }
  }, [profileData.careerInterests, careerInterestsList]);

  // 4. get activities
  useEffect(() => {
    const fetchActivities = async () => {
      try {
        const res = await activityAPI.getAllActivities();
        if (res.data) {
          setActivities(res.data.map(a => a));
        }
      } catch (e) {
        console.error('Failed to fetch activities', e);
      }
    };
    fetchActivities();
  }, []);

  // 5. skill gap
  useEffect(() => {
    if (!userId) return;
    const fetchSkillGaps = async () => {
      try {
        const res = await skillAPI.getSkillGaps(userId);
        if (res.data) {
          setSkillGaps(res.data);
        }
      } catch (e) {
        console.error('Failed to fetch skill gaps', e);
      }
    };
    fetchSkillGaps();
  }, [userId, profileData]);

  // get recommended content
  useEffect(() => {
    const fetchRecommendations = async () => {
      // console.log('=== start to get recommended content ===');
      // console.log('user ID:', userId);

      // check if user has profile, if not, empty data
      const hasProfile = profileData.programOfStudy || profileData.careerInterests;
      if (!hasProfile) {
        // console.log('user has no profile, empty data');
        setRecommendedActivity({
          title: " ",
          description: " "
        });
        setRecommendedTestimonial({
          name: " ",
          degree: " ",
          career: " "
        });
        return;
      }

      try {
        // console.log('calling recommender API...');
        const [activityRes, testimonialRes] = await Promise.all([
          recommenderAPI.getFirstRecommendedActivity(),
          recommenderAPI.getFirstRecommendedTestimonials()
        ]);

        // set recommended activity
        if (activityRes.data) {
          // console.log('set recommended activity:', activityRes.data);
          setRecommendedActivity(activityRes.data);
        } else {
          setRecommendedActivity(null);
          // console.log('=====activity is empty====')
        }

        // set recommended testimonial
        if (testimonialRes.data) {
          // console.log('=========testimonialRes.data:', testimonialRes.data);
          setRecommendedTestimonial(testimonialRes.data);
        } else {
          setRecommendedTestimonial(null);
        }

      } catch (error) {
        console.log('use mock data to feedback');
        setRecommendedActivity({
          title: " ",
          description: " "
        });
        setRecommendedTestimonial({
          name: " ",
          degree: " ",
          career: " "
        });
      }
    };
    fetchRecommendations();
  }, [userId, profileData.programOfStudy, profileData.careerInterests]);

  const validateForm = () => {
    const newErrors = {};
    const requiredFields = ['programOfStudy', 'careerInterests', 'softSkills', 'technicalSkills'];

    requiredFields.forEach(field => {
      if (field === 'softSkills' || field === 'technicalSkills') {
        // softSkills and technicalSkills are arrays, check array length
        if (!formData[field] || !Array.isArray(formData[field]) || formData[field].length === 0) {
          newErrors[field] = t('profile.requiredError');
        }
      } else {
        // other fields are strings
        if (!formData[field] || formData[field].trim() === '') {
          newErrors[field] = t('profile.requiredError');
        }
      }
    });

    // extra check: if creating profile, must select career interest
    const hasProfile = profileData.programOfStudy || profileData.careerInterests;
    if (!hasProfile && (!formData.careerInterests || formData.careerInterests.trim() === '')) {
      newErrors['careerInterests'] = t('profile.selectCareerError');
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };


  const handleInputChange = (field, value) => {
    setFormData(prev => ({
      ...prev,
      [field]: field === 'softSkills' || field === 'technicalSkills' ? value : value
    }));
    if (errors[field]) {
      setErrors(prev => ({
        ...prev,
        [field]: ''
      }));
    }

    // when user select career interest, update careerInterestId and reset technical skills
    if (field === 'careerInterests') {
      const careerInterestObj = careerInterestsList.find(ci => ci.name === value);
      if (careerInterestObj) {
        console.log(`Career interest changed to: ${value}, resetting technical skills`);
        setFormData(prev => ({
          ...prev,
          careerInterestId: careerInterestObj.id,
          technicalSkills: [] // reset technical skills
        }));
        setTechnicalSkillsReset(true); // set reset tip
        // 3 seconds later, clear tip
        setTimeout(() => setTechnicalSkillsReset(false), 3000);
      }
    }
  };

  const handleEdit = () => {
    setIsEditing(true);
    setFormData(profileData);
    setErrors({});
  };

  const handleSave = async () => {
    if (!validateForm()) {
      console.log('Form has errors, cannot save');
      return;
    }
    setLoading(true);
    // use formData.careerInterestId first, if not, use name to find
    let careerInterestId = formData.careerInterestId;
    if (!careerInterestId) {
      const careerInterestObj = careerInterestsList.find(ci => ci.name === formData.careerInterests);
      careerInterestId = careerInterestObj ? careerInterestObj.id : null;
    }
    if (!careerInterestId) {
      setErrors(prev => ({
        ...prev,
        careerInterests: t('profile.selectCareerError')
      }));
      setLoading(false);
      return;
    }

    const technicalSkillIds = formData.technicalSkills.map(name => {
      const obj = technicalSkillsOptions.find(ts => ts.name === name);
      // console.log(`mapping "${name}" ->`, obj ? `ID: ${obj.id}` : 'not found');
      if (!obj) {
        console.log(`technicalSkillsOptions:`, technicalSkillsOptions.map(s => s.name));
      }
      return obj ? obj.id : null;
    }).filter(Boolean);

    console.log('after mapping, technicalSkillIds:', technicalSkillIds);

    // map campus activity name to ID
    const campusActivityIds = formData.campusActivities.map(name => {
      const obj = activities.find(act => act.title === name);
      return obj ? obj.id : null;
    }).filter(Boolean);

    // show selected activities details
    if (formData.campusActivities && formData.campusActivities.length > 0) {
      // console.log('=== selected campus activities details ===');
      formData.campusActivities.forEach((activityName, index) => {
        const activity = activities.find(act => act.title === activityName);
        if (activity) {
          console.log(`activity ${index + 1}:`, {
            name: activity.title,
            id: activity.id,
            description: activity.description
          });
        } else {
          console.log(`activity ${index + 1}: not found - ${activityName}`);
        }
      });
    } else {
      console.log('user has no campus activity');
    }

    const dataToSend = {
      ...formData,
      career_interest_id: careerInterestId, // use id
      technical_skill_ids: technicalSkillIds,
      campus_activity_ids: campusActivityIds, // add campus activity IDs
      avatar: avatar
    };
    // Check if profile exists, decide to create or update
    const hasProfile = profileData.programOfStudy || profileData.careerInterests;
    let response;
    try {
      if (hasProfile) {
        response = await profileAPI.updateProfile(userId, dataToSend);
      } else {
        // when creating profile, need to pass correct field names
        const createData = {
          ...formData,
          career_interest_id: careerInterestId,
          soft_skills: formData.softSkills,
          technical_skill_ids: technicalSkillIds,
          campus_activity_ids: campusActivityIds, // add campus activity IDs
          avatar: avatar
        };
        response = await profileAPI.createProfile(userId, createData);
      }
      if (response.data) {
        setIsEditing(false);
        setProfileData(formData);
        // console.log('Profile saved successfully!');
      }
    } catch (error) {
      // console.error('Failed to save profile:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleCancel = () => {
    setIsEditing(false);
    setFormData(profileData);
    setErrors({}); // Clear errors
  };

  const handleAvatarChange = (e) => {

    const file = e.target.files[0];
    if (file) {

      // check file type
      if (!file.type.startsWith('image/')) {
        // console.error('selected file is not image type');
        alert(t('profile.imageTypeError'));
        return;
      }

      if (file.size > 5 * 1024 * 1024) {
        // console.error('file is too large');
        alert(t('profile.imageSizeError'));
        return;
      }

      setAvatar(file);
      setAvatarUrl(URL.createObjectURL(file));
      // console.log('file set successfully');
    } else {
      // console.log('no file selected');
    }
  };


  const handleActionClick = (index) => {
    if (index === 0) {
      // First button - Alumni Testimonials -> Alumni page
      navigate('/alumni');
    } else if (index === 1) {
      // Second button - Courses and Activities -> Activities page
      navigate('/activities');
    }
  };


  return (
    <>
      <Header />
      {loading && (
        <Box className="loading-overlay">
          <CircularProgress />
        </Box>
      )}
      <div className="profile-container">

        <div className='profile-content'>


          <div className="profile-main">
            <div className="avatar-container">
              <img
                src={avatarUrl || defaultAvatar}
                alt="avatar"
                className="avatar-image"
              />
              {isEditing && (
                <>
                  <input
                    id="avatar-upload"
                    type="file"
                    accept="image/*"
                    className="avatar-upload-input"
                    onChange={handleAvatarChange}
                    onClick={(e) => {
                      // console.log('file input box clicked');
                      // clear previous value, ensure can select the same file again
                      e.target.value = '';
                    }}
                  />
                  <label htmlFor="avatar-upload">
                    <button
                      type="button"
                      className="upload-btn"
                      onClick={(e) => {
                        // console.log('Upload button clicked');
                        // prevent default behavior, let label handle click
                        e.preventDefault();
                        // manually trigger file selection
                        document.getElementById('avatar-upload').click();
                      }}
                    >
                      {t('profile.upload')}
                    </button>
                  </label>
                </>
              )}
            </div>

            <div className="profile-form">
              <div className="form-left-column">
                <InputField label={t('profile.programOfStudy')} field="programOfStudy" placeholder={t('profile.placeholders.programOfStudy')} isEditing={isEditing} formData={formData} handleInputChange={handleInputChange} error={errors['programOfStudy']} required />
                <InputField label={t('profile.workExperiences')} field="workExperiences" placeholder={t('profile.placeholders.workExperiences')} isEditing={isEditing} formData={formData} handleInputChange={handleInputChange} error={errors['workExperiences']} />
                <InputField label={t('profile.certifications')} field="certifications" placeholder={t('profile.placeholders.certifications')} isEditing={isEditing} formData={formData} handleInputChange={handleInputChange} error={errors['certifications']} />
                <ActivitiesSelectField label={t('profile.campusActivities')} field="campusActivities" isEditing={isEditing} formData={formData} handleInputChange={handleInputChange} error={errors['campusActivities']} options={activities} />
              </div>
              <div className="form-right-column">
                <CareerSelectField
                  label={t('profile.careerInterests')}
                  field="careerInterests"
                  isEditing={isEditing}
                  formData={formData}
                  handleInputChange={handleInputChange}
                  error={errors['careerInterests']}
                  required
                  options={careerInterestsList.map(ci => ci.name)}
                />


                <SkillsSelectField label={t('profile.softSkills')} field="softSkills" isEditing={isEditing} formData={formData} handleInputChange={handleInputChange} error={errors['softSkills']} required skillsList={mockCommonSkills} />
                <SkillsSelectField2
                  label={t('profile.technicalSkills')}


                  field="technicalSkills"
                  isEditing={isEditing}
                  formData={formData}
                  handleInputChange={handleInputChange}
                  error={errors['technicalSkills']}
                  required
                  skillsList={technicalSkillsOptions.map(skill => skill.name)}
                />
                {technicalSkillsReset && isEditing && (
                  <div style={{
                    color: '#1976d2',
                    fontSize: '12px',
                    marginTop: '4px',
                    marginLeft: '14px',
                    fontStyle: 'italic'
                  }}>
                    {t('profile.technicalSkillsReset')}
                  </div>
                )}
              </div>
              <div className="buttons">
                {!isEditing ? (
                  (() => {
                    const hasProfile = profileData.programOfStudy || profileData.careerInterests;
                    return (
                      <button onClick={handleEdit}>{hasProfile ? t('profile.edit') : t('profile.create')}</button>
                    );
                  })()
                ) : (
                  <>
                    <button onClick={handleSave}>{t('profile.save')}</button>
                    <button onClick={handleCancel}>{t('profile.cancel')}</button>
                  </>
                )}
              </div>
            </div>
          </div>

          <div className="skills-row">
            <div className="current-skills">
              <h3>{t('profile.currentSkills')}</h3>
              <div className="skills-display">
                <div className="tag-list">
                  {(() => {
                    const allSkills = [...(profileData.softSkills || []), ...(profileData.technicalSkills || [])];
                    console.log('Current Skills Debug:', {
                      softSkills: profileData.softSkills,
                      technicalSkills: profileData.technicalSkills,
                      allSkills: allSkills
                    });
                    const renderedSkills = allSkills
                      .map(skill => skill.trim())
                      .filter(Boolean)
                      .map((skill, idx) => (
                        <span key={idx} className="tag">{skill}</span>
                      ));
                    return renderedSkills.length > 0 ? renderedSkills : (
                      <span className="profile-empty">{t('profile.emptySkills')}</span>
                    );
                  })()}
                </div>
              </div>
            </div>
            <div className="skill-gap">
              <h3>{t('profile.skillGaps')}</h3>
              <div className="skills-display">
                <div className="tag-list">
                  {skillGaps.length > 0 ? (
                    skillGaps.map((skill, idx) => (
                      <span key={"gap-tech-" + idx} className="tag">{skill.name}</span>
                    ))
                  ) : (
                    <span className="profile-empty">{t('profile.emptySkillGaps')}</span>
                  )}
                </div>
              </div>
            </div>
          </div>

          <div className="suggested-actions">
            <h3>{t('profile.suggestedActions')}</h3>
            {(() => {
              return null;
            })()}
            <div className="cards">
              <div className="card">
                <h4>{t('profile.alumniTestimonials')}</h4>
                <div className="card-body">
                  {recommendedTestimonial
                    ? (
                      <>
                        <div className='content'><strong>{t('profile.name')}:</strong> {recommendedTestimonial.name}</div>
                        <div className='content'><strong>{t('profile.degree')}:</strong> {recommendedTestimonial.degree}</div>
                        <div className='content'><strong>{t('profile.career')}:</strong> {recommendedTestimonial.career}</div>
                      </>
                    )
                    : <span className="profile-empty">{t('profile.emptyAlumniRecommendation')}</span>}
                </div>
                <button
                  onClick={() => handleActionClick(0)}
                  className="action-btn"
                >
                  {t('profile.more')}
                </button>
              </div>

              <div className="card">
                <h4>{t('profile.coursesAndActivities')}</h4>
                <div className="card-body">
                  {recommendedActivity
                    ? (
                      <>
                        <div className='content'><strong>{t('profile.title')}:</strong> {recommendedActivity.title}</div>

                        <div className='content'><strong>{t('profile.description')}:</strong> {recommendedActivity.description}</div>
                      </>
                    )
                    : <span className="profile-empty">{t('profile.emptyActivityRecommendation')}</span>}
                </div>
                <button
                  onClick={() => handleActionClick(1)}
                  className="action-btn"
                >
                  {t('profile.more')}
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>


    </>
  );
};

export default ProfilePage;

import React from 'react';
import { Input, Button } from 'antd';
import { useTranslation } from 'react-i18next';

const { Search } = Input;

function SearchBar({ onSearch }) {
  const { t } = useTranslation();

  return (
    <div className="searchbar-container">
      <Search
        placeholder={t('activity.searchPlaceholder')}
        enterButton={
          <Button
            type="primary"
            style={{
              backgroundColor: '#d8ccdb',
              borderColor: '#d8ccdb',
              color: 'black',
            }}
          >
            {t('activity.button')}
          </Button>
        }
        size="large"
        allowClear
        onSearch={onSearch}
        style={{ width: '100%' }}
      />
    </div >
  );
}

export default SearchBar;

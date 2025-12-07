import React, { useState, useEffect } from 'react';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';

interface PersonalizationSettingsProps {
  // Define any props if needed, e.g., to pass initial settings or callbacks
}

const PersonalizationSettings: React.FC<PersonalizationSettingsProps> = () => {
  const {siteConfig} = useDocusaurusContext();
  const [difficulty, setDifficulty] = useState<string>(
    localStorage.getItem('preferredDifficulty') || 'all'
  );
  const [preferredTopics, setPreferredTopics] = useState<string[]>(
    JSON.parse(localStorage.getItem('preferredTopics') || '[]')
  );

  useEffect(() => {
    localStorage.setItem('preferredDifficulty', difficulty);
  }, [difficulty]);

  useEffect(() => {
    localStorage.setItem('preferredTopics', JSON.stringify(preferredTopics));
  }, [preferredTopics]);

  const handleDifficultyChange = (event: React.ChangeEvent<HTMLSelectElement>) => {
    setDifficulty(event.target.value);
  };

  const handleTopicChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const topic = event.target.value;
    if (event.target.checked) {
      setPreferredTopics((prev) => [...prev, topic]);
    } else {
      setPreferredTopics((prev) => prev.filter((t) => t !== topic));
    }
  };

  // For demonstration, let's assume some available topics
  const availableTopics = ['ROS 2', 'Humanoid Robotics', 'Vision-Language-Action', 'Digital Twin'];

  return (
    <div style={{ padding: '20px', border: '1px solid #ccc', borderRadius: '8px', margin: '20px 0' }}>
      <h3>Personalization Settings</h3>
      <div>
        <label htmlFor="difficulty">Preferred Difficulty:</label>
        <select id="difficulty" value={difficulty} onChange={handleDifficultyChange}>
          <option value="all">All</option>
          <option value="beginner">Beginner</option>
          <option value="intermediate">Intermediate</option>
          <option value="advanced">Advanced</option>
        </select>
      </div>
      <div style={{ marginTop: '15px' }}>
        <h4>Preferred Topics:</h4>
        {availableTopics.map((topic) => (
          <label key={topic} style={{ marginRight: '15px' }}>
            <input
              type="checkbox"
              value={topic}
              checked={preferredTopics.includes(topic)}
              onChange={handleTopicChange}
            />
            {topic}
          </label>
        ))}
      </div>
      <p style={{ marginTop: '20px', fontSize: '0.9em', color: '#666' }}>
        (Settings are saved in your browser's local storage. Content filtering logic needs to be implemented in Docusaurus to utilize these preferences.)
      </p>
    </div>
  );
};

export default PersonalizationSettings;

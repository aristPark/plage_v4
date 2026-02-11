import { useState } from 'react';
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000'
});

function App() {
  const [viewMode, setViewMode] = useState('none');
  const [formData, setFormData] = useState({
    user_id: '',
    user_pass: '',
    user_name: ''
  });

  
}

export default App

import React, { useState } from 'react';
import {
  Box,
  TextField,
  Button,
  Paper,
  Typography,
  Grid,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  CircularProgress,
  Alert,
  LinearProgress,
} from '@mui/material';
import axios from 'axios';

const models = [
  { value: 'naive_bayes', label: 'Naive Bayes' },
  { value: 'random_forest', label: 'Random Forest' },
  { value: 'svm', label: 'SVM' },
];

function TextClassification() {
  const [text, setText] = useState('');
  const [selectedModel, setSelectedModel] = useState('naive_bayes');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const sampleText = `This paper presents a comprehensive study on the effectiveness of mRNA-based COVID-19 vaccines against various SARS-CoV-2 variants. We analyzed data from 26 peer-reviewed studies involving over 250,000 vaccinated individuals. Our findings indicate that mRNA vaccines demonstrate 88% efficacy against the original strain, 73% against the Delta variant, and 64% against the Omicron variant. The study also examines neutralizing antibody titers and symptomatic infection rates. However, limitations include the observational nature of most studies and potential confounding factors.`;

  const handleSubmit = async () => {
    if (!text.trim()) {
      setError('Lütfen metin giriniz');
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await axios.post('http://localhost:5000/api/predict', {
        text: text,
        model: selectedModel,
      });

      setResult(response.data);
    } catch (err) {
      setError(err.response?.data?.error || 'Bir hata oluştu');
    } finally {
      setLoading(false);
    }
  };

  const handleClear = () => {
    setText('');
    setResult(null);
    setError(null);
  };

  const handleLoadSample = () => {
    setText(sampleText);
  };

  return (
    <Grid container spacing={3}>
      <Grid item xs={12} md={6}>
        <Paper sx={{ p: 3, height: '100%' }}>
          <Typography variant="h6" gutterBottom>
            Enter your text
          </Typography>
          <TextField
            fullWidth
            multiline
            rows={12}
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="Makale özetini buraya yapıştırın..."
            variant="outlined"
            sx={{ mb: 2 }}
          />
          
          <FormControl fullWidth sx={{ mb: 2 }}>
            <InputLabel>Choose a classification model</InputLabel>
            <Select
              value={selectedModel}
              onChange={(e) => setSelectedModel(e.target.value)}
              label="Choose a classification model"
            >
              {models.map((model) => (
                <MenuItem key={model.value} value={model.value}>
                  {model.label}
                </MenuItem>
              ))}
            </Select>
          </FormControl>

          <Box sx={{ display: 'flex', gap: 2 }}>
            <Button
              variant="outlined"
              onClick={handleClear}
              disabled={loading}
              sx={{ flex: 1 }}
            >
              Clear
            </Button>
            <Button
              variant="contained"
              onClick={handleSubmit}
              disabled={loading}
              sx={{ flex: 1 }}
            >
              {loading ? <CircularProgress size={24} /> : 'Submit'}
            </Button>
          </Box>

          <Button
            variant="text"
            onClick={handleLoadSample}
            sx={{ mt: 1 }}
            size="small"
          >
            Load Sample Text
          </Button>
        </Paper>
      </Grid>

      <Grid item xs={12} md={6}>
        <Paper sx={{ p: 3, height: '100%' }}>
          <Typography variant="h6" gutterBottom>
            Predicted Label
          </Typography>

          {loading && (
            <Box sx={{ mt: 2 }}>
              <LinearProgress />
              <Typography variant="body2" sx={{ mt: 1 }} align="center">
                Analyzing...
              </Typography>
            </Box>
          )}

          {error && (
            <Alert severity="error" sx={{ mt: 2 }}>
              {error}
            </Alert>
          )}

          {result && !loading && (
            <Box sx={{ mt: 2 }}>
              <Box
                sx={{
                  p: 2,
                  border: '1px solid #e0e0e0',
                  borderRadius: 1,
                  mb: 3,
                  bgcolor: result.prediction === 'Human' ? '#e8f5e9' : '#fff3e0',
                }}
              >
                <Typography variant="h5" gutterBottom>
                  {result.prediction === 'Human' ? '👤 Human' : '🤖 AI'}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Model: {result.model.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())}
                </Typography>
              </Box>

              <Box sx={{ mt: 3 }}>
                <Typography variant="subtitle2" gutterBottom>
                  Probability Scores
                </Typography>
                <Box sx={{ mt: 2 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                    <Typography variant="body2">Human</Typography>
                    <Typography variant="body2" fontWeight="bold">
                      {result.human_probability}%
                    </Typography>
                  </Box>
                  <LinearProgress
                    variant="determinate"
                    value={result.human_probability}
                    sx={{ height: 8, borderRadius: 1, mb: 2 }}
                  />

                  <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                    <Typography variant="body2">AI</Typography>
                    <Typography variant="body2" fontWeight="bold">
                      {result.ai_probability}%
                    </Typography>
                  </Box>
                  <LinearProgress
                    variant="determinate"
                    value={result.ai_probability}
                    color="warning"
                    sx={{ height: 8, borderRadius: 1 }}
                  />
                </Box>
              </Box>
            </Box>
          )}

          {!result && !loading && !error && (
            <Box
              sx={{
                mt: 4,
                textAlign: 'center',
                color: 'text.secondary',
              }}
            >
              <Typography variant="body2">
                Metin girin ve tahmin için Submit butonuna tıklayın
              </Typography>
            </Box>
          )}
        </Paper>
      </Grid>
    </Grid>
  );
}

export default TextClassification;


import React, { useState } from 'react';
import {
  Box,
  TextField,
  Button,
  Paper,
  Typography,
  Grid,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  CircularProgress,
  Alert,
  LinearProgress,
} from '@mui/material';
import axios from 'axios';

function ModelComparison() {
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);

  const sampleText = `This study explores the impact of social media platforms on self-expression, social interaction, and identity formation among young adults. Based on qualitative interviews with 50 participants, we examine how curated online personas affect real-world identities. Our findings reveal that social media shapes identity through peer validation and algorithmic visibility. The research highlights the dual role of social media as both a tool for self-exploration and a source of social pressure. While some users report empowerment, others experience anxiety and self-doubt.`;

  const handleSubmit = async () => {
    if (!text.trim()) {
      setError('Lütfen metin giriniz');
      return;
    }

    setLoading(true);
    setError(null);
    setResults(null);

    try {
      const response = await axios.post('http://localhost:5000/api/predict-all', {
        text: text,
      });

      setResults(response.data.predictions);
    } catch (err) {
      setError(err.response?.data?.error || 'Bir hata oluştu');
    } finally {
      setLoading(false);
    }
  };

  const handleClear = () => {
    setText('');
    setResults(null);
    setError(null);
  };

  const handleLoadSample = () => {
    setText(sampleText);
  };

  return (
    <Grid container spacing={3}>
      <Grid item xs={12} md={6}>
        <Paper sx={{ p: 3 }}>
          <Typography variant="h6" gutterBottom>
            Enter your text
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
            See how each model classifies the same input text.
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
        <Paper sx={{ p: 3 }}>
          <Typography variant="h6" gutterBottom>
            Model Predictions
          </Typography>

          {loading && (
            <Box sx={{ mt: 2 }}>
              <LinearProgress />
              <Typography variant="body2" sx={{ mt: 1 }} align="center">
                Analyzing with all models...
              </Typography>
            </Box>
          )}

          {error && (
            <Alert severity="error" sx={{ mt: 2 }}>
              {error}
            </Alert>
          )}

          {results && !loading && (
            <TableContainer sx={{ mt: 2, maxHeight: 600 }}>
              <Table stickyHeader>
                <TableHead>
                  <TableRow>
                    <TableCell><strong>Model</strong></TableCell>
                    <TableCell align="center"><strong>Prediction</strong></TableCell>
                    <TableCell align="right"><strong>Human %</strong></TableCell>
                    <TableCell align="right"><strong>AI %</strong></TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {results.map((result, index) => (
                    <TableRow key={index}>
                      <TableCell>{result.model}</TableCell>
                      <TableCell align="center">
                        <Box
                          sx={{
                            display: 'inline-block',
                            px: 1.5,
                            py: 0.5,
                            borderRadius: 1,
                            bgcolor: result.prediction === 'Human' ? '#e8f5e9' : '#fff3e0',
                            fontWeight: 'medium',
                          }}
                        >
                          {result.prediction === 'Human' ? '👤 Human' : '🤖 AI'}
                        </Box>
                      </TableCell>
                      <TableCell align="right">
                        <Typography
                          variant="body2"
                          color={result.human_probability > 50 ? 'success.main' : 'text.secondary'}
                          fontWeight={result.human_probability > 50 ? 'bold' : 'normal'}
                        >
                          {result.human_probability}%
                        </Typography>
                      </TableCell>
                      <TableCell align="right">
                        <Typography
                          variant="body2"
                          color={result.ai_probability > 50 ? 'warning.main' : 'text.secondary'}
                          fontWeight={result.ai_probability > 50 ? 'bold' : 'normal'}
                        >
                          {result.ai_probability}%
                        </Typography>
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </TableContainer>
          )}

          {!results && !loading && !error && (
            <Box
              sx={{
                mt: 4,
                textAlign: 'center',
                color: 'text.secondary',
              }}
            >
              <Typography variant="body2">
                Metin girin ve tüm modellerin tahminlerini görmek için Submit butonuna tıklayın
              </Typography>
            </Box>
          )}
        </Paper>
      </Grid>
    </Grid>
  );
}

export default ModelComparison;


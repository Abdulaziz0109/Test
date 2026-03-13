
import React from 'react';
import { Box, Grid, Typography } from '@mui/material';
import LowAttendanceAlerts from '../../components/analytics/LowAttendanceAlerts';
import PaymentAnomalies from '../../components/analytics/PaymentAnomalies';
import PopularClubsCard from '../../components/analytics/PopularClubsCard';
import RiskIndicators from '../../components/analytics/RiskIndicators';

const AIAnalyticsTab = () => {
  return (
    <Box sx={{ p: 3 }}>
      <Typography variant="h4" component="h1" sx={{ mb: 3 }}>
        AI-Powered Analytics
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} md={6} lg={4}>
          <RiskIndicators />
        </Grid>
        <Grid item xs={12} md={6} lg={4}>
          <LowAttendanceAlerts />
        </Grid>
        <Grid item xs={12} md={6} lg={4}>
          <PaymentAnomalies />
        </Grid>
        <Grid item xs={12} md={6} lg={4}>
          <PopularClubsCard />
        </Grid>
      </Grid>
    </Box>
  );
};

export default AIAnalyticsTab;

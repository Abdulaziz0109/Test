
import React, { useMemo } from 'react';
import { Paper, Typography, List, ListItem, ListItemIcon, ListItemText, CircularProgress, Tooltip } from '@mui/material';
import {
    Warning as OverdueIcon,
    HourglassEmpty as PendingIcon,
    TrendingUp as UnusualAmountIcon
} from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { api } from '../../services/api';

const PaymentAnomalies = () => {
    const { data, isLoading } = useQuery({ 
        queryKey: ['analyticsData'], // Use the same common query key
        queryFn: api.getAnalyticsData 
    });

    const anomalies = useMemo(() => {
        if (!data) return [];
        const { payments } = data;
        const allAnomalies = [];

        // Anomaly 1: Overdue payments
        payments
            .filter(p => p.status === 'overdue')
            .forEach(p => allAnomalies.push({ type: 'Overdue', childName: p.childName, details: `Payment of ${p.amount} was due on ${p.date}` }));

        // Anomaly 2: Pending payments (close to due date - not implemented in mock, just showing pending)
        payments
            .filter(p => p.status === 'pending')
            .forEach(p => allAnomalies.push({ type: 'Pending', childName: p.childName, details: `Payment of ${p.amount} is pending for ${p.date}` }));

        // Anomaly 3: Unusually high payments
        const averagePayment = payments.reduce((acc, p) => acc + p.amount, 0) / payments.length;
        payments
            .filter(p => p.amount > averagePayment * 1.5) // e.g., 50% above average
            .forEach(p => allAnomalies.push({ type: 'Unusual Amount', childName: p.childName, details: `High payment of ${p.amount}` }));

        return allAnomalies;
    }, [data]);

    const getIcon = (type) => {
        switch(type) {
            case 'Overdue': return <OverdueIcon color="error" />;
            case 'Pending': return <PendingIcon color="warning" />;
            case 'Unusual Amount': return <UnusualAmountIcon color="info" />;
            default: return null;
        }
    }

    return (
        <Paper sx={{ p: 2, height: '100%' }}>
            <Typography variant="h6" sx={{ mb: 1 }}>Payment Anomalies</Typography>
            {isLoading ? <CircularProgress /> : (
                <List dense sx={{ maxHeight: 200, overflow: 'auto' }}>
                    {anomalies.length > 0 ? (
                        anomalies.map((anomaly, index) => (
                            <Tooltip key={index} title={anomaly.details} placement="right">
                                <ListItem>
                                    <ListItemIcon>
                                        {getIcon(anomaly.type)}
                                    </ListItemIcon>
                                    <ListItemText 
                                        primary={`${anomaly.type}: ${anomaly.childName}`}
                                    />
                                </ListItem>
                            </Tooltip>
                        ))
                    ) : (
                        <ListItem>
                            <ListItemText primary="No payment anomalies detected." />
                        </ListItem>
                    )}
                </List>
            )}
        </Paper>
    );
};

export default PaymentAnomalies;

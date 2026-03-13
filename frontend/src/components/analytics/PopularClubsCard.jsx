
import React, { useMemo } from 'react';
import { Paper, Typography, List, ListItem, ListItemIcon, ListItemText, CircularProgress, Chip } from '@mui/material';
import { Star as PopularIcon, Whatshot as TrendingIcon } from '@mui/icons-material';
import { useQuery } from '@tanstack/react-query';
import { api } from '../../services/api';

const PopularClubsCard = () => {
    const { data, isLoading } = useQuery({ 
        queryKey: ['analyticsData'], // Use the same common query key
        queryFn: api.getAnalyticsData 
    });

    const { popularClubs, trendingClubs } = useMemo(() => {
        if (!data) return { popularClubs: [], trendingClubs: [] };
        const { clubs, children } = data;

        // Calculate member count for each club
        const clubsWithMemberCount = clubs.map(club => ({
            ...club,
            memberCount: children.filter(c => c.club_ids.includes(club.id)).length
        }));

        // Most popular clubs (by member count)
        const popular = [...clubsWithMemberCount]
            .sort((a, b) => b.memberCount - a.memberCount)
            .slice(0, 2); // Top 2

        // Trending clubs (e.g., smaller clubs that are nearly full - a simple heuristic)
        const trending = clubsWithMemberCount
            .filter(club => club.memberCount / club.capacity > 0.7 && club.memberCount / club.capacity < 1)
            .slice(0, 2); // Top 2

        return { popularClubs: popular, trendingClubs: trending };
    }, [data]);

    return (
        <Paper sx={{ p: 2, height: '100%' }}>
            <Typography variant="h6" sx={{ mb: 1 }}>Club Insights</Typography>
            {isLoading ? <CircularProgress /> : (
                <>
                    <Typography variant="subtitle2" sx={{ mt: 1 }}>Most Popular</Typography>
                    <List dense>
                        {popularClubs.map(club => (
                            <ListItem key={club.id}>
                                <ListItemIcon><PopularIcon color="primary" /></ListItemIcon>
                                <ListItemText primary={club.name} secondary={`${club.memberCount} members`} />
                            </ListItem>
                        ))}
                    </List>

                    <Typography variant="subtitle2" sx={{ mt: 2 }}>Trending</Typography>
                    <List dense>
                        {trendingClubs.length > 0 ? trendingClubs.map(club => (
                             <ListItem key={club.id}>
                                <ListItemIcon><TrendingIcon color="secondary" /></ListItemIcon>
                                <ListItemText primary={club.name} />
                                <Chip label={`${Math.round((club.memberCount / club.capacity) * 100)}% full`} size="small"/>
                            </ListItem>
                        )) : <ListItem><ListItemText primary="No specific trends detected." /></ListItem>}
                    </List>
                </>
            )}
        </Paper>
    );
};

export default PopularClubsCard;

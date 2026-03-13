
import {
    mockChildrenData,
    mockClubsData,
    mockAttendanceData,
    mockPaymentsData,
    mockKindergartens,
    mockUser
} from '../mockData';

// Simulate API delay
const simulateDelay = (data, delay = 300) => {
    return new Promise(resolve => {
        setTimeout(() => {
            resolve(data);
        }, delay);
    });
};

/**
 * API Service Layer
 * In a real app, this would make actual HTTP requests (e.g., using fetch or axios).
 * The VITE_NEXT_PUBLIC_API_URL from .env.local would be used here.
 */
// const API_URL = import.meta.env.VITE_NEXT_PUBLIC_API_URL;

export const api = {
    getUser: () => simulateDelay(mockUser),

    getDashboardStats: () => {
        const totalChildren = mockChildrenData.length;
        const totalClubs = mockClubsData.length;
        const totalRevenue = mockPaymentsData
            .filter(p => p.status === 'paid')
            .reduce((sum, p) => sum + p.amount, 0);
        const overduePayments = mockPaymentsData.filter(p => p.status === 'overdue').length;

        return simulateDelay({
            totalChildren, 
            totalClubs, 
            totalRevenue,
            overduePayments
        });
    },

    getChildren: () => simulateDelay(mockChildrenData),

    getClubs: () => simulateDelay(mockClubsData),

    getAttendance: () => simulateDelay(mockAttendanceData),

    getPayments: () => simulateDelay(mockPaymentsData),

    getKindergartenLocations: () => simulateDelay(mockKindergartens),

    // New function for analytics data
    getAnalyticsData: () => {
        return simulateDelay({
            children: mockChildrenData,
            clubs: mockClubsData,
            attendance: mockAttendanceData,
            payments: mockPaymentsData
        })
    },

    // Example of a POST request simulation
    addChild: (newChild) => {
        const newId = Math.max(...mockChildrenData.map(c => c.id)) + 1;
        const child = { id: newId, ...newChild };
        mockChildrenData.push(child);
        return simulateDelay(child, 500);
    },

    updateChild: (childId, updatedData) => {
        const index = mockChildrenData.findIndex(c => c.id === childId);
        if (index !== -1) {
            mockChildrenData[index] = { ...mockChildrenData[index], ...updatedData };
            return simulateDelay(mockChildrenData[index]);
        }
        return Promise.reject('Child not found');
    },
};


// Centralized Mock Data for the entire application

export const mockUser = {
  id: 'user01',
  name: 'John Doe',
  role: 'admin', // 'admin' or 'teacher'
};

export const mockChildrenData = [
  { id: 1, name: 'Ali Valiyev', age: 5, group: 'A', club_ids: [1, 3] },
  { id: 2, name: 'Zarina Karimova', age: 4, group: 'B', club_ids: [2] },
  { id: 3, name: 'Timur Yusupov', age: 5, group: 'A', club_ids: [3] },
  { id: 4, name: 'Lola Ahmedova', age: 3, group: 'C', club_ids: [1, 2] },
  { id: 5, name: 'Ulugbek Nazarov', age: 4, group: 'B', club_ids: [5] },
  { id: 6, name: 'Madina Aliyeva', age: 5, group: 'A', club_ids: [3, 4] },
];

export const mockClubsData = [
  { id: 1, name: 'Chess Club', teacher: 'Mr. Smith', capacity: 20 },
  { id: 2, name: 'Art & Craft', teacher: 'Ms. Jones', capacity: 15 },
  { id: 3, name: 'Robotics', teacher: 'Mr. Brown', capacity: 12 },
  { id: 4, name: 'Kids Yoga', teacher: 'Ms. Davis', capacity: 10 },
  { id: 5, name: 'English Speaking Club', teacher: 'Ms. Wilson', capacity: 18 },
];

export const mockAttendanceData = [
  { id: 1, date: '2024-05-20', child_id: 1, club_id: 1, status: 'present' },
  { id: 2, date: '2024-05-20', child_id: 4, club_id: 1, status: 'absent' },
  { id: 3, date: '2024-05-21', child_id: 1, club_id: 3, status: 'present' },
  { id: 4, date: '2024-05-21', child_id: 3, club_id: 3, status: 'present' },
];

export const mockPaymentsData = [
  { id: 1, childId: 1, childName: 'Ali Valiyev', amount: 250000, status: 'paid', date: '2024-05-05' },
  { id: 2, childId: 2, childName: 'Zarina Karimova', amount: 250000, status: 'paid', date: '2024-05-06' },
  { id: 3, childId: 4, childName: 'Lola Ahmedova', amount: 250000, status: 'overdue', date: '2024-05-01' },
  { id: 4, childId: 3, childName: 'Timur Yusupov', amount: 250000, status: 'pending', date: '2024-06-01' },
];

export const mockKindergartens = [
  { id: 1, name: 'Sunshine Kindergarten', position: [41.3111, 69.2797], childCount: 45, status: 'Active' },
  { id: 2, name: 'Happy Kids Center', position: [41.3050, 69.2489], childCount: 60, status: 'Full' },
  { id: 3, name: 'Little Explorers Academy', position: [41.3333, 69.3333], childCount: 52, status: 'Active' },
  { id: 4, name: 'Creative Minds Preschool', position: [41.2891, 69.2072], childCount: 30, status: 'Waiting' },
];

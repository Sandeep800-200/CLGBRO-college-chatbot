
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS chatbot_kb;
DROP TABLE IF EXISTS timetables;
DROP TABLE IF EXISTS courses;


CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
);


CREATE TABLE chatbot_kb (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL,
    keywords TEXT NOT NULL, 
    answer TEXT NOT NULL
);


CREATE TABLE timetables (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    course_code TEXT NOT NULL,      
    course_name TEXT NOT NULL,      
    semester TEXT NOT NULL,         
    day_of_week TEXT NOT NULL,      
    start_time TEXT NOT NULL,       
    end_time TEXT NOT NULL,        
    room_number TEXT,               
    instructor TEXT,                
    UNIQUE(course_code, semester, day_of_week, start_time) 
);


CREATE TABLE courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    program TEXT NOT NULL,        
    semester TEXT NOT NULL,       
    course_code TEXT NOT NULL UNIQUE, 
    course_name TEXT NOT NULL,    
    credits INTEGER NOT NULL,     
    description TEXT,             
    UNIQUE(program, semester, course_code)
);



INSERT INTO chatbot_kb (category, keywords, answer) VALUES
('greeting', 'hello,hi,hey,greeting', 'Hello! I am the University Information Bot. How can I assist you today?'),
('farewell', 'bye,goodbye,see you', 'Goodbye! Have a great day.'),
('fees', 'fees,cost,tuition,price,charges', 'Please specify the course you are interested in for fee details. Generally, B.Tech fees are around INR 1,50,000 per year, and MBA fees are around INR 2,00,000 per year.'),
('courses_general', 'courses,programs,degrees,subjects,study,list courses', 'Here are the courses for B.Tech CSE 3rd Semester:'), -- <--- MODIFIED ANSWER
('deadlines', 'assignment,deadline,submission,due date', 'Assignment deadlines vary by course. Please check your course portal or speak to your respective faculty for specific dates.'),
('timetable_general', 'timetable,schedule,classes,lectures', 'Here is the timetable for B.Tech CSE 3rd Semester:'), -- <--- MODIFIED ANSWER
('exam_timetable', 'exam,exams,examination,exam schedule,test,tests,final', 'The examination timetable is usually released one month prior to the exams. Please refer to the official university notice board or website.'),
('internal_exam', 'internal exam,internal test,midterm', 'Internal exams are usually conducted mid-semester. Specific dates will be communicated by your department.'),
('lab_timetable', 'lab,laboratory,practicals,lab schedule', 'Lab timetables are typically provided by your department at the beginning of each semester. Please check with your lab coordinator.'),
('about_bot', 'who are you,what are you,about you', 'I am an AI-powered University Information Chatbot designed to answer your queries about the university.'),
('thank_you', 'thank you,thanks,ok,got it', 'You''re welcome! Is there anything else I can help with?');



INSERT INTO timetables (course_code, course_name, semester, day_of_week, start_time, end_time, room_number, instructor) VALUES
('CSE301', 'Data Structures', 'B.Tech CSE 3rd Sem', 'Monday', '09:00 AM', '10:00 AM', '201', 'Dr. Veena'),
('CSE301', 'Data Structures', 'B.Tech CSE 3rd Sem', 'Wednesday', '09:00 AM', '10:00 AM', '201', 'Dr. Veena'),
('MTH301', 'Mathematics', 'B.Tech CSE 3rd Sem', 'Monday', '10:00 AM', '11:00 AM', '202', 'Prof. Gautam Priya'),
('MTH301', 'Mathematics', 'B.Tech CSE 3rd Sem', 'Wednesday', '10:00 AM', '11:00 AM', '202', 'Prof. Gautam Priya'),
('PHY301', 'Physics', 'B.Tech CSE 3rd Sem', 'Tuesday', '11:00 AM', '12:00 PM', '305', 'Dr. Sripan'),
('PHY301', 'Physics', 'B.Tech CSE 3rd Sem', 'Thursday', '11:00 AM', '12:00 PM', '305', 'Dr. Sripan'),
('CSE302', 'Operating Systems', 'B.Tech CSE 3rd Sem', 'Tuesday', '09:00 AM', '10:00 AM', '203', 'Prof. Veena'),
('CSE302', 'Operating Systems', 'B.Tech CSE 3rd Sem', 'Friday', '09:00 AM', '10:00 AM', '203', 'Prof. Veena'),
('CSL301', 'Lab', 'B.Tech CSE 3rd Sem', 'Wednesday', '02:00 PM', '04:00 PM', 'Lab-C', 'Dr. Veena');



INSERT INTO timetables (course_code, course_name, semester, day_of_week, start_time, end_time, room_number, instructor) VALUES
('MBA501', 'Managerial Economics', 'MBA 1st Sem', 'Monday', '10:00 AM', '11:30 AM', 'MBA-101', 'Prof. Gupta'),
('MBA501', 'Managerial Economics', 'MBA 1st Sem', 'Wednesday', '10:00 AM', '11:30 AM', 'MBA-101', 'Prof. Gupta'),
('MBA502', 'Organizational Behavior', 'MBA 1st Sem', 'Tuesday', '09:00 AM', '10:30 AM', 'MBA-102', 'Dr. Rao');



INSERT INTO courses (program, semester, course_code, course_name, credits, description) VALUES
('B.Tech CSE', '3rd Sem', 'CSE301', 'Data Structures', 4, 'Study of fundamental data structures and algorithms.'),
('B.Tech CSE', '3rd Sem', 'MTH301', 'Mathematics', 3, 'Foundations of discrete mathematics for computer science.'),
('B.Tech CSE', '3rd Sem', 'PHY301', 'Physics', 3, 'Introduction to the principles of  mechanics.'),
('B.Tech CSE', '3rd Sem', 'CSE302', 'Operating Systems', 4, 'Concepts of operating systems, processes, memory management.'),
('B.Tech CSE', '3rd Sem', 'CSL301', 'Data Structures Lab', 2, 'Practical implementation of data structures.'),
('MBA', '1st Sem', 'MBA501', 'Managerial Economics', 3, 'Application of economic principles to business decision-making.'),
('MBA', '1st Sem', 'MBA502', 'Organizational Behavior', 3, 'Study of individual and group behavior in organizations.'),
('BCA', '1st Sem', 'BCA101', 'Introduction to Programming C', 4, 'Basics of programming using the C language.'),
('BCA', '1st Sem', 'MTH101', 'Applied Mathematics I', 3, 'Mathematical concepts relevant to computer applications.'),
('BCA', '1st Sem', 'ENG101', 'Communication Skills', 2, 'Development of effective communication skills.');
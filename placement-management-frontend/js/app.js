
// Navigation menu
function toggleMenu() {
    const nav = document.getElementById('mainNav');
    if (nav) nav.classList.toggle('open');
}

// Show or hide password
function togglePassword(id, button) {
    const field = document.getElementById(id);
    if (!field) return;

    const show = field.type === 'password';
    field.type = show ? 'text' : 'password';
    button.textContent = show ? 'Hide' : 'Show';
}

// Login using Flask API
async function loginUser(event) {
    event.preventDefault();

    const username = document.getElementById('email').value.trim();
    const password = document.getElementById('password').value;

    try {
        const response = await fetch('http://127.0.0.1:5000/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                username: username,
                password: password
            })
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.message);
            return;
        }

        // Save logged-in user information
        sessionStorage.setItem(
            'loggedInUser',
            JSON.stringify(result.user)
        );
console.log("Saved user:", sessionStorage.getItem('loggedInUser'));
        // Redirect according to user role
        const role = result.user.role.trim().toLowerCase();

        if (role === 'student') {
            window.location.href = 'dashboard.html';
        }
        else if (role === 'company') {
            window.location.href = 'company_dashboard.html';
        }
        else if (
            role === 'officer' ||
            role === 'placement officer'
        ) {
            window.location.href = 'officer_dashboard.html';
        }
        else {
            sessionStorage.removeItem('loggedInUser');
            alert('Unknown account role: ' + role);
        }

    } catch (error) {
        console.error('Login error:', error);
        alert('Unable to connect to the server.');
    }
}

// Registration placeholder
function demoRegister(event) {
    event.preventDefault();
    alert('Registration functionality will be connected soon.');
}

// Sidebar
function toggleSidebar() {
    const side = document.querySelector('.sidebar');
    if (side) side.classList.toggle('open');
}

// Fetch student records from Flask API
async function loadStudents() {
    try {
        const response = await fetch(
            'http://127.0.0.1:5000/students'
        );

        if (!response.ok) {
            throw new Error('Unable to fetch student records');
        }

        const students = await response.json();

        console.log('Student Records:', students);

        const studentList = document.getElementById('studentList');

        if (studentList) {
            studentList.innerHTML = students.map(student => `
                <tr>
                    <td>${student.StudentID}</td>
                    <td>${student.StudentName}</td>
                    <td>${student.Email}</td>
                    <td>${student.CGPA}</td>
                </tr>
            `).join('');
        }

    } catch (error) {
        console.error('Student loading error:', error);

        const studentList = document.getElementById('studentList');

        if (studentList) {
            studentList.innerHTML = `
                <tr>
                    <td colspan="4">Unable to load student records.</td>
                </tr>
            `;
        }
    }
}

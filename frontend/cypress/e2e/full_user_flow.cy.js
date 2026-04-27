describe('Full user flow test', () => {
  const email = `testuser_${Date.now()}@example.com`;
  const password = 'StrongPass1';

  it('Visits dashboard and clicks login button', () => {
    cy.visit('http://localhost:5173/');
    cy.contains('Log in').click();
    cy.url().should('include', '/login');
  });

  it('Registers a new user', () => {
    cy.visit('http://localhost:5173/');
    cy.contains('Log in').click();
    cy.url().should('include', '/login');
    cy.get('.login-title').should('contain', 'Login');

    cy.get('.toggle-link').contains(/create one/i).click();
    cy.get('.login-title').should('contain', 'Register');

    cy.get('input[placeholder="Email"]').type(email);
    cy.get('input[placeholder="Password"]').type(password);
    cy.get('input[placeholder="Confirm Password"]').type(password);
    cy.get('button').contains(/register/i).click();

    cy.get('.login-title').should('contain', 'Login');
  });

  it('Logs in, profile, alumnis, course', () => {
    cy.visit('http://localhost:5173/');
    cy.contains('Log in').click();
    cy.url().should('include', '/login');

    cy.get('input[placeholder="Email"]').type(email);
    cy.get('input[placeholder="Password"]').type(password);
    cy.get('button').contains(/login/i).click();

    // after login direct to Dashboard automatically
    cy.url().should('eq', 'http://localhost:5173/');
    cy.window().then((win) => {
      expect(win.localStorage.getItem('token')).to.not.be.null;
      expect(win.localStorage.getItem('userId')).to.not.be.null;
    });

    // direct to Profile
    cy.get('.section-2-text', { timeout: 8000 }).should('exist').click();
    cy.url().should('include', '/profile');

    //  Create profile
    cy.contains('Create').click();
    cy.get('body').then(($body) => {
      console.log($body.html());
    });

    cy.get('input[placeholder="Enter your program of study"]').type('Computer Science');

    // Career
    cy.get('.career-select').click();
    cy.contains('Civil Engineer').click({ force: true });

    // wait reset notice
    cy.contains('Technical skills have been reset').should('exist');

    // softSkills \ technicalSkills
    cy.get('.skills-select').click();
    cy.contains('Communication').click({ force: true });
    cy.get('body').click(0, 0);
    cy.get('ul[role="listbox"]').should('not.exist');

    cy.get('.skills-select2').click();
    cy.contains('Civil 3D').click({ force: true });
    cy.get('body').click(0, 0);

    cy.contains('Save').click();

    // click “Alumni Testimonials”  More button
    cy.get('.card').contains('Alumni Testimonials').parent().within(() => {
      cy.get('.action-btn').click();
    });

    // direct to /alumni 
    cy.url().should('include', '/alumni');
    cy.get('.alumni-card').should('exist');

    // pagination test
    cy.get('button').contains('Next').click();
    cy.get('button').contains('Prev').click();

    // recommend mode test
    cy.get('.recommend-button').click();
    cy.get('.recommend-button').click();

    // searchBox test
    cy.get('.search-input').type('Engineer');
    cy.get('.search-button').click();

    // filter test
    cy.get('.alumni-card').should('exist');
    cy.get('select.filter-select').eq(0)
      .should('contain', 'Civil 3D')
      .select('Civil 3D');

    cy.get('.alumni-card').should('exist');
    // click GradOut to Dashboard
    cy.get('.app-logo').click();
    cy.url().should('eq', 'http://localhost:5173/');

    // direct to Profile
    cy.get('.section-4-text', { timeout: 8000 }).should('exist').click();


    cy.url().should('include', '/activities');

  });
});


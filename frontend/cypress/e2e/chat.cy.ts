describe('Czat z asystentem', () => {
  beforeEach(() => {
    cy.visit('/');
  });

  it('wysyła wiadomość i wyświetla odpowiedź asystenta', () => {
    cy.intercept('POST', '/api/v1/agent/chat').as('chat');

    cy.get('input[aria-label="Wiadomość"]').type('Jaka pogoda w Rzymie?');
    cy.contains('button', 'Wyślij').click();

    cy.wait('@chat')
      .its('request.body')
      .should('deep.equal', {
        messages: [{ role: 'user', content: 'Jaka pogoda w Rzymie?' }],
      });

    cy.contains('Jaka pogoda w Rzymie?').should('be.visible');
    cy.contains(
      'Tryb testowy: to deterministyczna odpowiedź asystenta.',
    ).should('be.visible');
    cy.get('input[aria-label="Wiadomość"]').should('have.value', '');
  });

  it('pokazuje błąd, gdy backend zwraca 500', () => {
    cy.intercept('POST', '/api/v1/agent/chat', {
      statusCode: 500,
      body: { detail: 'Internal Server Error' },
    }).as('chat');

    cy.get('input[aria-label="Wiadomość"]').type('Zaplanuj wycieczkę');
    cy.contains('button', 'Wyślij').click();

    cy.wait('@chat');
    cy.get('[role="alert"]').should(
      'have.text',
      'Serwer zwrócił błąd HTTP 500.',
    );
    cy.get('input[aria-label="Wiadomość"]').should(
      'have.value',
      'Zaplanuj wycieczkę',
    );
  });
});

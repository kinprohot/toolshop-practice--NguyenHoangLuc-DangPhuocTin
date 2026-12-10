Feature: Product search and cart workflow
  As a shopper
  I want to search for a product and add it to my cart
  So that I can verify its price before checkout

  Background:
    Given I am on the home page

  Scenario Outline: Search for a product and verify its cart line total
    When I search for "<term>"
    And I open the product "<product>"
    And I add it to the cart with quantity <quantity>
    And I go to the cart
    Then the cart shows "<product>" with quantity <quantity>
    And the line total equals the unit price times <quantity>

    Examples:
      | term    | product            | quantity |
      | pliers  | Combination Pliers | 1        |
      | hammer  | Claw Hammer        | 3        |

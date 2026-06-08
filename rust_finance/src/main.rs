use std::collections::HashMap;

struct Transaction {
    kind: String,
    symbol: String,
    shares: f64,
    price: f64,
    timestamp: String,
    }

impl Transaction {
    fn total_value(&self) -> f64 {
        self.shares * self.price
        }
    }

struct Position {
    shares: f64
    cost: f64
    avg_cost: f64
    }

fn calculate_positions(transactions: &[Transaction]) -> HashMap<String, Position> {
    let mut positions: HashMap<String, Position> = HashMap::new();

    for transaction in transactions {
        let position = positions
            .entry(transaction.symbol.clone())
            .or_insert(Position {
                shares: 0.0
                cost: 0.0
                avg_cost: 0.0
                })
        if transaction.kind.to_lowercase() == "buy"
            position.shares += transaction.shares
            position.cost += transaction.shares * transaction.price
        } else if transaction.kind.to_lowercase() == "sell" {

            }
    }

fn calculate_holdings(transactions: &[Transaction]) -> HashMap<String, f64> {
    let mut holdings: HashMap<String, f64> = HashMap::new();

    for transaction in transactions {
        let current_shares = holdings
            .entry(transaction.symbol.clone())
            .or_insert(0.0);
        }

        if transaction.kind.to_lowercase() == "buy" {
            *current_shares += transaction.shares;
            }
        else if transaction.kind.to_lowercase == "sell" {
            *current_shares -= transaction.shares;
            }

    holdings

    }

fn main() {
    let transactions = vec![
        Transaction {
        kind: String::from("buy"),
        symbol: String::from("AAPL"),
        shares: 10.0,
        price: 100.0,
        timestamp: String::from("2026-05-11T22:00:00"),
        };
         Transaction {
            kind: String::from("buy"),
            symbol: String::from("AAPL"),
            shares: 5.0,
            price: 120.0,
            timestamp: String::from("2026-05-12T10:00:00"),
        },
        Transaction {
            kind: String::from("sell"),
            symbol: String::from("AAPL"),
            shares: 3.0,
            price: 130.0,
            timestamp: String::from("2026-05-13T10:00:00"),
        },
        Transaction {
            kind: String::from("buy"),
            symbol: String::from("VOO"),
            shares: 2.0,
            price: 500.0,
            timestamp: String::from("2026-05-14T10:00:00"),
        },
    ];

   let holdings = calculate_holdings(&transactions)

    println!("Kind: {}", transaction.kind);
    println!("Symbol: {}", transaction.symbol);
    println!("Shares: {}", transaction.shares);
    println!("Price: {}", transaction.price);
    println!("Timestamp: {}", transaction.timestamp);
    println!("Total value: {}", transaction.total_value());
    }
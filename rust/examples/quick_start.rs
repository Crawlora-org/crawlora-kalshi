use crawlora_kalshi::{Client, KalshiEventsParams, ModelKalshiEventsResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .kalshi
        .events(KalshiEventsParams {
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelKalshiEventsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}

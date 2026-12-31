//! One bounded JSON request on stdin, one JSON response on stdout.
use ailig_ai_sdk::handle;
use std::io::{self, Read};

fn main() -> io::Result<()> {
    let mut input = Vec::new();
    io::stdin().take(65537).read_to_end(&mut input)?;
    println!("{}", handle(&input));
    Ok(())
}

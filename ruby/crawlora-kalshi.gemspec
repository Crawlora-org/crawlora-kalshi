require_relative "lib/crawlora/kalshi/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-kalshi"
  spec.version = Crawlora::Kalshi::VERSION
  spec.summary = "Kalshi API client for Crawlora (21 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Kalshi API. Access public prediction markets, events, order books, and historical trades. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-kalshi", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-kalshi/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end

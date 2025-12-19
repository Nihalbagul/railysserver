ShopifyAPI::Context.setup(
  api_key: ENV['SHOPIFY_API_KEY'],
  api_secret_key: ENV['SHOPIFY_API_SECRET'],
  host: ENV['SHOPIFY_HOST'] || 'localhost:3000',
  scope: 'read_orders,read_products,read_inventory,read_customers',
  session_storage: ShopifyAPI::Auth::FileSessionStorage.new(path: 'tmp/shopify_sessions'),
  is_private: false,
  is_embedded: false,
  api_version: '2024-01'
)


module Api
  module V1
    class AuthController < ApplicationController
      def shopify
        shop = params[:shop]
        redirect_uri = "#{request.base_url}/api/v1/auth/shopify/callback"
        
        auth_url = ShopifyAPI::Auth::Oauth.auth_url(
          shop: shop,
          redirect_path: '/api/v1/auth/shopify/callback',
          scopes: ['read_orders', 'read_products', 'read_inventory', 'read_customers']
        )
        
        redirect_to auth_url
      end

      def callback
        shop = params[:shop]
        code = params[:code]
        
        begin
          session = ShopifyAPI::Auth::Oauth.token_exchange(
            shop: shop,
            code: code
          )
          
          # Store the access token (in production, use a database)
          # For now, we'll return it (in production, store securely)
          render json: {
            shop: shop,
            access_token: session.access_token,
            message: 'Authentication successful'
          }
        rescue => e
          render json: { error: 'Authentication failed', details: e.message }, status: :unauthorized
        end
      end
    end
  end
end


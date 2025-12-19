class ApplicationController < ActionController::API
  include ActionController::MimeResponds
  
  rescue_from StandardError, with: :handle_error

  private

  def handle_error(exception)
    Rails.logger.error "#{exception.class}: #{exception.message}"
    Rails.logger.error exception.backtrace.join("\n")
    
    render json: {
      error: 'Internal server error',
      message: exception.message
    }, status: :internal_server_error
  end
end


module Api
  module V1
    class QuestionsController < ApplicationController
      def create
        store_id = params[:store_id]
        question = params[:question]

        unless store_id.present? && question.present?
          return render json: { error: 'store_id and question are required' }, status: :bad_request
        end

        # Forward request to Python AI service
        python_service_url = ENV.fetch('PYTHON_SERVICE_URL', 'http://localhost:8000')
        
        begin
          response = HTTParty.post(
            "#{python_service_url}/analyze",
            body: {
              store_id: store_id,
              question: question
            }.to_json,
            headers: {
              'Content-Type' => 'application/json'
            },
            timeout: 30
          )

          if response.success?
            parsed_response = JSON.parse(response.body)
            render json: {
              answer: parsed_response['answer'],
              confidence: parsed_response['confidence'],
              query_used: parsed_response['query_used'],
              raw_data: parsed_response['raw_data']
            }, status: :ok
          else
            render json: { error: 'AI service error', details: response.body }, status: :internal_server_error
          end
        rescue HTTParty::Error, Timeout::Error => e
          render json: { error: 'Failed to connect to AI service', details: e.message }, status: :service_unavailable
        end
      end
    end
  end
end


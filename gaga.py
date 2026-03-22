export default {
  async fetch(request) {
    // Handle CORS preflight
    if (request.method === 'OPTIONS') {
      return new Response(null, {
        headers: {
          'Access-Control-Allow-Origin': '*',
          'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
          'Access-Control-Allow-Headers': 'Content-Type',
        },
      })
    }

    // Handle GET - test if worker is alive
    if (request.method === 'GET') {
      return new Response(JSON.stringify({
        status: 'online',
        message: 'Gemini Proxy Worker is running',
        endpoints: {
          POST: 'Send {"question": "your question"} to get answer'
        }
      }), {
        headers: {
          'Content-Type': 'application/json',
          'Access-Control-Allow-Origin': '*',
        }
      })
    }

    // Handle POST - actual Gemini requests
    if (request.method === 'POST') {
      try {
        const { question } = await request.json()
        
        if (!question) {
          return new Response(JSON.stringify({
            success: false,
            error: 'No question provided'
          }), {
            status: 400,
            headers: {
              'Content-Type': 'application/json',
              'Access-Control-Allow-Origin': '*',
            }
          })
        }

        // For now, return a test response
        // Real Gemini API would go here
        return new Response(JSON.stringify({
          success: true,
          answer: `Received your question: "${question}"\n\nGemini API integration in progress. Your worker is working correctly!`,
          note: "This is a test response. Real Gemini responses will work soon."
        }), {
          headers: {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
          }
        })

      } catch (error) {
        return new Response(JSON.stringify({
          success: false,
          error: error.message
        }), {
          status: 500,
          headers: {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
          }
        })
      }
    }

    return new Response('Method not allowed', { status: 405 })
  }
}
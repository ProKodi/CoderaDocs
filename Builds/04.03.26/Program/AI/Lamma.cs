



using System.Text;
using System.Text.Json;
using Microsoft.Extensions.Diagnostics.HealthChecks;

class Lamma{
    /// <summary> Клиент для с Ollama </summary>
    static HttpClient client;

    static Lamma(){
        client = new HttpClient();

        {
            StringContent content = new StringContent(
                JsonSerializer.Serialize( new {
                model = "gemma3:1b",
                prompt = "ping",
                stream = false,

                options = new{ num_predict = 1 }
            }),
                Encoding.UTF8,
                "application/json"
            );
            Task<HttpResponseMessage> res = client.PostAsync("http://localhost:11434/api/generate", content);
            res.Wait();
        }
    }


    public static void Init(){ Console.WriteLine("Lamma was inited"); }


    public static async Task<string> GetAnswer(string message){
        string? output = null;
        
        StringContent content = new StringContent(
            JsonSerializer.Serialize( new {
                model = "gemma3:1b",
                prompt = message,
                stream = false,

                options = new{ num_predict = 200 }
            }),
            Encoding.UTF8,
            "application/json"
        );
        HttpResponseMessage response = await client.PostAsync("http://localhost:11434/api/generate", content); 
        response.EnsureSuccessStatusCode();

        output = JsonDocument.Parse( await response.Content.ReadAsStringAsync() )
            .RootElement.GetProperty("response").GetString();

        if(output == null || output.Trim().Length <= 0){
            output = "Я не знаю что ответить на ваш запрос";
        }

        return output;
    }

}
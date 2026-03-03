



/*
TODO Для каждого сервиса сделать метод OptionsReload который будет менять параметры

*/


using System.Data;
using System.Text.Json.Nodes;

public class Server{
    protected Server(WebApplication app){
        app.MapGet("/answer", GetAnswer);
      //  app.MapGet("/", TestGet);

        /// Работа с параметрами
       // app.MapGet("/options", GetOptions);
      //  app.MapPatch("/options", SetOptions);
       
        /*app.Run(async (HttpContext context) => {
            await context.Response.WriteAsync("Page don't found");
        });*/
    }

    public static async Task GetAnswer(HttpContext mess){
        HttpResponse response = mess.Response;
        response.Headers.ContentType = "charset=utf-8"; // устанавливаем кодировку
        foreach(var i in mess.Request.Query){ 
            await response.WriteAsync($"{i.Key}: {i.Value}\n");
        }

            
        Console.WriteLine(mess);
        await response.WriteAsync("Параметры обновлены");
    }



    /// <summary> Запуск сайта </summary>
    public static async Task Start(string[] args){
        WebApplicationBuilder builder = WebApplication.CreateBuilder(
          //  new WebApplicationOptions { WebRootPath = ".\\Program\\wwwroot"}
        );
        using WebApplication app = builder.Build();

        // app.MapStaticAssets();  // добавляем поддержку статических файлов
        // Запрещаем кеширование стат файлов
        app.UseStaticFiles(new StaticFileOptions {
            OnPrepareResponse = ctx => {
                // Запрещаем кеширование браузером
                ctx.Context.Response.Headers["Cache-Control"] = "no-cache, no-store, must-revalidate";
                ctx.Context.Response.Headers["Pragma"] = "no-cache";
                ctx.Context.Response.Headers["Expires"] = "0";
            }
        });

        try{ 
            var server = new Server(app);
            await Task.Run(() => { app.Run(); }); 
        } catch{}
    }


}


public class Program{


    public static async Task Main(string[] args){
        try{

            Task task_server = Server.Start(args); 

            await task_server;
        }
        catch(Exception err){
        }

    }
}






- [Диаграмма прецидентов](#диаграмма-прецидентов)


# Диаграмма прецидентов
```plantuml
@startuml
left to right direction

actor "Анонимный пользователь" as AnonymousUser

actor "Ученик" as Student 
Student --|> AnonymousUser

actor "Преподаватель" as Teacher
Teacher --|> Student

actor "Администратор" as Admin
Admin --|> Teacher



rectangle "Учетки" {
    usecase "Авторизация" as Login
    usecase "Регистрация" as Registration
    usecase "Выход" as Exit
    usecase "Определить роль пользователя" as GetRole
    usecase "Изменить тип учетки" as ChangeTypeAccount
    usecase "Удалить учетную запись" as DeleteAccount
}

Registration ..> Login : <<include>>
Login ..> GetRole : <<include>>

AnonymousUser --> Login
AnonymousUser --> Registration
Student --> Exit
Student --> DeleteAccount
Admin --> ChangeTypeAccount



rectangle "Курсы" {
    usecase "Взаимодействие с курсами" as Interaction
        usecase "Показать личные курсы" as GetMyCourses
        usecase "Показать определеный курс" as GetCurrentCourse
        usecase "Подать запрос на вступление" as SendReqvest
        usecase "Показать каталог курсов" as GetCourses



    usecase "Создать курс" as CreateCourse
    usecase "Изменение курса" as ChangeCourse
        usecase "Проверка прав" as CheckPermission
            usecase "Удалить курс" as DeleteCourse
            usecase "Пригласить на курс" as InviteOnCourse

}
GetMyCourses ..> Interaction: <<extend>>
GetCurrentCourse ..> Interaction: <<extend>>
SendReqvest ..> Interaction: <<extend>>
GetCourses ..> Interaction: <<extend>>




CheckPermission ..> ChangeCourse : <<include>>
    DeleteCourse ..> CheckPermission : <<extend>>
    InviteOnCourse ..> CheckPermission : <<extend>>


Student --> Interaction
Teacher --> ChangeCourse
Teacher --> CreateCourse





@enduml
```

rectangle "Курс" {

    rectangle "Учебник" {
        usecase "Дать карту модулей" as GetMapModls
        usecase "Дать определеный модуль" as GetModul

        
        usecase "Изменить карту модулей" as ChangeMapModls
        usecase "Изменить определеный модуль" as ChangeModul

        usecase "Добавить модуль" as AppendModul
    }
    ChangeMapModls ..> GetMapModls : <<include>>
    ChangeModul ..> GetModul : <<include>>
    

    Student --> GetMapModls
    Student --> GetModul

    Teacher --> ChangeMapModls
    Teacher --> ChangeModul
    Teacher --> AppendModul



    
    rectangle "Тестировщик кода" {
        usecase "Протестировать код"
    }


    rectangle "Сообщение" {
        usecase "Написать сообщение"
        usecase "Написать в предложку"
    }

    usecase "Показать доступные курсы" as GetCourses

    usecase "Показать определеный курс" as GetCurrentCourse


}
GetCourses ..> Login : <<include>>
GetCurrentCourse ..> GetCourses : <<include>>

Student --> GetCourses
Student --> GetCurrentCourse
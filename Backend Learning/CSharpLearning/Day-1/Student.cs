

// class Student
// {
//     public string Name;
//     public int Age;

//     public void Display() {
//         Console.WriteLine($"name is {Name}");
//         Console.WriteLine($"age is {Age}");
//     }
// }


class Student {
     
    public string Name;
    public int Age;

    public Student(string name,int age) {
        Console.WriteLine("student object created");
        Name = name;
        Age = age;
    }
}

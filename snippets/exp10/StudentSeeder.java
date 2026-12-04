package edu.birzeit.encs5150.exp10.services;

import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

import edu.birzeit.encs5150.exp10.models.Student;
import edu.birzeit.encs5150.exp10.repositories.StudentRepository;

// Runs once, after the server has started. Fills an empty table with the six students.
@Component
public class StudentSeeder implements CommandLineRunner {

    private final StudentRepository repository;

    public StudentSeeder(StudentRepository repository) {
        this.repository = repository;
    }

    @Override
    public void run(String... args) {
        if (repository.count() > 0) {
            return;                         // already has data: keep it
        }
        repository.save(student("Ahmad", 21));
        repository.save(student("Omar", 22));
        repository.save(student("Sara", 20));
        repository.save(student("Yousef", 23));
        repository.save(student("Rania", 21));
        repository.save(student("Kareem", 22));
    }

    private static Student student(String name, int age) {
        Student student = new Student();
        student.setName(name);
        student.setAge(age);
        return student;
    }
}

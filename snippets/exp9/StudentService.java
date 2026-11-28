package edu.birzeit.encs5150.exp9.services;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

import org.springframework.stereotype.Service;

import edu.birzeit.encs5150.exp9.models.Student;

@Service
public class StudentService {

    private final List<Student> students = new ArrayList<>();
    private int nextId = 1;

    public StudentService() {
        add(student("Ahmad", 21));
        add(student("Omar", 22));
        add(student("Sara", 20));
        add(student("Yousef", 23));
        add(student("Rania", 21));
        add(student("Kareem", 22));
    }

    private static Student student(String name, int age) {
        Student student = new Student();
        student.setName(name);
        student.setAge(age);
        return student;
    }

    public synchronized List<Student> findAll() {
        return new ArrayList<>(students);
    }

    public synchronized Optional<Student> findById(int id) {
        return students.stream().filter(s -> s.getId() == id).findFirst();
    }

    // The server chooses the id, whatever the client sent
    public synchronized Student add(Student student) {
        student.setId(nextId++);
        students.add(student);
        return student;
    }

    public synchronized Optional<Student> update(int id, Student changes) {
        Optional<Student> found = findById(id);
        found.ifPresent(s -> {
            s.setName(changes.getName());
            s.setAge(changes.getAge());
        });
        return found;
    }

    public synchronized boolean delete(int id) {
        return students.removeIf(s -> s.getId() == id);
    }
}

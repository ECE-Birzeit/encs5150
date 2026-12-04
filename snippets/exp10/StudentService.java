package edu.birzeit.encs5150.exp10.services;

import java.util.List;
import java.util.Optional;

import org.springframework.stereotype.Service;

import edu.birzeit.encs5150.exp10.models.Student;
import edu.birzeit.encs5150.exp10.repositories.StudentRepository;

@Service
public class StudentService {

    private final StudentRepository repository;

    public StudentService(StudentRepository repository) {
        this.repository = repository;
    }

    public List<Student> findAll() {
        return repository.findAll();
    }

    public Optional<Student> findById(int id) {
        return repository.findById(id);
    }

    public List<Student> search(String text) {
        return repository.findByNameContainingIgnoreCase(text);
    }

    // The database chooses the id, whatever the client sent
    public Student add(Student student) {
        student.setId(null);
        return repository.save(student);
    }

    public Optional<Student> update(int id, Student changes) {
        return repository.findById(id).map(s -> {
            s.setName(changes.getName());
            s.setAge(changes.getAge());
            return repository.save(s);
        });
    }

    public boolean delete(int id) {
        if (!repository.existsById(id)) {
            return false;
        }
        repository.deleteById(id);
        return true;
    }
}

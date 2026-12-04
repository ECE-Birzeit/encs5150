package edu.birzeit.encs5150.exp10.repositories;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;

import edu.birzeit.encs5150.exp10.models.Student;

// No class, no code: Spring Data JPA writes the implementation when the server starts
public interface StudentRepository extends JpaRepository<Student, Integer> {

    // A query from the method's name: WHERE UPPER(name) LIKE UPPER('%text%')
    List<Student> findByNameContainingIgnoreCase(String text);
}

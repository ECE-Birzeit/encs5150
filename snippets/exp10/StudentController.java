package edu.birzeit.encs5150.exp10.controllers;

import java.net.URI;
import java.util.List;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import edu.birzeit.encs5150.exp10.models.Student;
import edu.birzeit.encs5150.exp10.services.StudentService;

@RestController
@RequestMapping("/students")
public class StudentController {

    private final StudentService service;

    public StudentController(StudentService service) {
        this.service = service;
    }

    // GET /students
    @GetMapping
    public List<Student> getAll() {
        return service.findAll();
    }

    // GET /students/3
    @GetMapping("/{id}")
    public ResponseEntity<Student> getOne(@PathVariable int id) {
        return ResponseEntity.of(service.findById(id));
    }

    // GET /students/search?name=sa
    @GetMapping("/search")
    public List<Student> search(@RequestParam String name) {
        return service.search(name);
    }

    // POST /students  with {"name":"Ahmad","age":21} in the body
    @PostMapping
    public ResponseEntity<Student> add(@RequestBody Student student) {
        if (!isValid(student)) {
            return ResponseEntity.badRequest().build();
        }
        Student saved = service.add(student);
        return ResponseEntity.created(URI.create("/students/" + saved.getId())).body(saved);
    }

    // PUT /students/3  with the new name and age in the body
    @PutMapping("/{id}")
    public ResponseEntity<Student> update(@PathVariable int id, @RequestBody Student student) {
        if (!isValid(student)) {
            return ResponseEntity.badRequest().build();
        }
        return ResponseEntity.of(service.update(id, student));
    }

    // DELETE /students/3
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable int id) {
        if (service.delete(id)) {
            return ResponseEntity.noContent().build();
        }
        return ResponseEntity.notFound().build();
    }

    private boolean isValid(Student student) {
        return student.getName() != null && !student.getName().isBlank()
                && student.getName().length() <= 50 && student.getAge() > 0;
    }
}

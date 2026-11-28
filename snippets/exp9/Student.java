package edu.birzeit.encs5150.exp9.models;

public class Student {

    private int id;
    private String name;
    private int age;

    // Jackson builds a Student from JSON with this empty constructor, then the setters
    public Student() {
    }

    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public int getAge() {
        return age;
    }

    public void setAge(int age) {
        this.age = age;
    }
}

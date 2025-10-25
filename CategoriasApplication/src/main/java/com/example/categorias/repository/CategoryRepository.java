package com.example.categorias.repository;

import org.springframework.data.jpa.repository.JpaRepository;

import com.example.categorias.model.Category;

public interface CategoryRepository extends JpaRepository<Category, Long> {   
}

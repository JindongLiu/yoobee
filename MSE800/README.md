# YOOBEE MSE 2026-11

## Introduction

This repository contains my Python exercises and personal practice 
for the Master of Software Engineering programme at Yoobee Colleges.

## Course Information

- Institution: Yoobee Colleges
- Programme: Master of Software Engineering
- Course: MSE800 - Professional Software Engineering
- Programming Language: Python

## Purpose

To record my learning progress, improve my programming skills,
and complete weekly coding exercises.

# git commands
## 一、首次将本地项目推送到 GitHub
- 假设 GitHub 上已经创建了一个空仓库。
- 1	git init	初始化本地 Git 仓库, automatically make a .git文件
- 2-	git status	查看文件状态
- 3	git add .	将所有改动添加到暂存区（stage）
- 4	git commit -m "Initial commit"	提交到本地仓库
- 5	git branch -M main	将当前分支重命名为 main
- 6 	git remote add origin 仓库地址	关联远程仓库
- 7	git push -u origin main	推送到远程 main 分支
## 二、以后每次修改代码后的操作
- 不需要再次初始化，也不需要再次关联远程仓库。
- git status
- git add .
- git commit -m "Update code"
- git push test
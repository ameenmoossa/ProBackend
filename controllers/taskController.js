const Task = require('../models/Task');
const ErrorResponse = require('../utils/errorResponse');

exports.getTasks = async (req, res, next) => {
  try {
    let query;
    const reqQuery = { ...req.query };
    const removeFields = ['select', 'sort', 'page', 'limit', 'search'];
    removeFields.forEach(param => delete reqQuery[param]);

    let queryStr = JSON.stringify(reqQuery);
    queryStr = queryStr.replace(/\b(gt|gte|lt|lte|in)\b/g, match => `$${match}`);
    const parsedQuery = JSON.parse(queryStr);

    if (req.query.search) {
      parsedQuery.title = { $regex: req.query.search, $options: 'i' };
    }

    query = Task.find(parsedQuery).populate('assignee');

    if (req.query.sort) {
      const sortBy = req.query.sort.split(',').join(' ');
      query = query.sort(sortBy);
    } else {
      query = query.sort('-createdAt');
    }

    const page = parseInt(req.query.page, 10) || 1;
    const limit = parseInt(req.query.limit, 10) || 10;
    const startIndex = (page - 1) * limit;
    
    const total = await Task.countDocuments(parsedQuery);
    query = query.skip(startIndex).limit(limit);

    const tasks = await query;

    res.status(200).json({
      data: tasks,
      total,
      page,
      limit
    });
  } catch (err) {
    next(err);
  }
};

exports.getTask = async (req, res, next) => {
  try {
    const task = await Task.findById(req.params.id).populate('assignee');
    if (!task) {
      return next(new ErrorResponse(`Task not found with id of ${req.params.id}`, 404));
    }
    res.status(200).json(task);
  } catch (err) {
    next(err);
  }
};

exports.createTask = async (req, res, next) => {
  try {
    if (req.body.assigneeId === "") {
      delete req.body.assigneeId;
    }
    const task = await Task.create(req.body);
    const populatedTask = await Task.findById(task._id).populate('assignee');
    res.status(201).json(populatedTask);
  } catch (err) {
    next(err);
  }
};

exports.updateTask = async (req, res, next) => {
  try {
    if (req.body.assigneeId === "") {
      req.body.assigneeId = null;
    }
    const task = await Task.findByIdAndUpdate(req.params.id, req.body, {
      new: true,
      runValidators: true
    }).populate('assignee');
    
    if (!task) {
      return next(new ErrorResponse(`Task not found with id of ${req.params.id}`, 404));
    }
    res.status(200).json(task);
  } catch (err) {
    next(err);
  }
};

exports.deleteTask = async (req, res, next) => {
  try {
    const task = await Task.findById(req.params.id);
    if (!task) {
      return next(new ErrorResponse(`Task not found with id of ${req.params.id}`, 404));
    }
    await task.deleteOne();
    res.status(200).json({});
  } catch (err) {
    next(err);
  }
};

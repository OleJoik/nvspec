local source = debug.getinfo(1, "S").source:sub(2)
local package_root = vim.fs.dirname(
    vim.fs.dirname(vim.fs.dirname(source))
)

vim.opt.runtimepath:prepend(vim.fn.getcwd())
vim.opt.runtimepath:prepend(package_root)

local nvspec = require("nvspec")
local directory = arg[1] or "tests"
local filter = arg[2]
local discovered_files, discovered_tests = nvspec.discover(directory, filter)

if discovered_files == 0 then
    io.stderr:write("Warning: no spec files found in " .. directory .. "\n")
    vim.cmd("cquit 2")
elseif discovered_tests == 0 then
    local message = filter and ("no tests match %q"):format(filter)
        or "no tests registered"
    io.stderr:write("Warning: " .. message .. " in " .. directory .. "\n")
    vim.cmd("cquit 2")
elseif not nvspec.run() then
    vim.cmd("cquit 1")
end

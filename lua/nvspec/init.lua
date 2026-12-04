local M = {}
local tests = {}
local current_suite
local test_filter

function M.describe(name, define_tests)
    local parent = current_suite
    current_suite = parent and parent .. " > " .. name or name
    define_tests()
    current_suite = parent
end

function M.it(name, run_test)
    local full_name = current_suite .. " > " .. name
    if test_filter and not full_name:find(test_filter, 1, true) then return end
    tests[#tests + 1] = {
        name = full_name,
        run = run_test,
    }
end

function M.discover(directory, filter)
    tests = {}
    current_suite = nil
    test_filter = filter
    local files = vim.fs.find(function(name)
        return name:match("_spec%.lua$") ~= nil
    end, {
        path = directory,
        type = "file",
        limit = math.huge,
    })
    table.sort(files)
    for _, path in ipairs(files) do
        dofile(path)
    end
    return #files, #tests
end

local ANSI_RED = "31"
local ANSI_GREEN = "32"
local use_color = vim.uv.guess_handle(1) == "tty"
    and os.getenv("NO_COLOR") == nil

local function paint(code, text)
    if not use_color then return text end
    return "\27[" .. code .. "m" .. text .. "\27[0m"
end

local function write_line(text)
    io.stdout:write(text .. "\n")
    io.stdout:flush()
end

function M.run()
    local pending_tests = tests
    tests = {}
    current_suite = nil
    test_filter = nil
    local passed, failed, failed_names = 0, 0, {}
    for _, test in ipairs(pending_tests) do
        local ok, err = xpcall(test.run, tostring)
        if not ok and err == "Keyboard interrupt" then
            error(err, 0)
        end
        if ok then
            passed = passed + 1
            write_line(paint(ANSI_GREEN, "PASS" .. " " .. test.name))
        else
            failed = failed + 1
            failed_names[#failed_names + 1] = test.name
            write_line(paint(ANSI_RED, "FAIL" .. " " .. test.name))
            write_line("  " .. err)
        end
    end
    write_line(("\n%s, %s"):format(
        paint(ANSI_GREEN, tostring(passed) .. " passed"),
        paint(ANSI_RED, tostring(failed) .. " failed")
    ))
    if failed > 0 then
        write_line("\nFailed tests:")
        for _, name in ipairs(failed_names) do write_line("  " .. name) end
    end
    tests = {}
    current_suite = nil
    test_filter = nil
    return failed == 0
end

return M

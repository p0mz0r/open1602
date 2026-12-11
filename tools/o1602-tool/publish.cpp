// SPDX-License-Identifier: GPL-3.0-or-later

#include "publish.hpp"

#include <cerrno>
#include <cstdio>
#include <random>
#include <string>
#include <system_error>

#include "annokit/core/file.hpp"

#if defined(_WIN32)
#ifndef WIN32_LEAN_AND_MEAN
#define WIN32_LEAN_AND_MEAN
#endif
#ifndef NOMINMAX
#define NOMINMAX
#endif
#include <windows.h>
#else
#include <unistd.h>
#endif

namespace o1602::tool {

namespace fs = std::filesystem;
using annokit::core::ErrorCode;
using annokit::core::make_error;

namespace {

/// Moves `from` to `to` in one step; over a file there only with `replace`.
std::error_code move_in(const fs::path& from, const fs::path& to, bool replace) {
#if defined(_WIN32)
    const DWORD flags = MOVEFILE_WRITE_THROUGH | (replace ? MOVEFILE_REPLACE_EXISTING : 0);
    if (MoveFileExW(from.c_str(), to.c_str(), flags) == 0) {
        return {static_cast<int>(GetLastError()), std::system_category()};
    }
    return {};
#else
    std::error_code ec;
    if (replace) {
        fs::rename(from, to, ec);
    } else if (::link(from.c_str(), to.c_str()) != 0) {  // fails when `to` exists
        ec = {errno, std::generic_category()};
    } else {
        fs::remove(from, ec);
    }
    return ec;
#endif
}

}  // namespace

annokit::core::Status publish_file(const fs::path& out, std::span<const std::uint8_t> data, bool replace) {
    std::random_device seed;
    for (int attempt = 0; attempt < 16; ++attempt) {
        fs::path staging = out;
        staging += "." + std::to_string(seed()) + ".part";
        // "x": created here, never a file that was there (C11).
#if defined(_WIN32)
        std::FILE* f = _wfopen(staging.c_str(), L"wbx");
#else
        std::FILE* f = std::fopen(staging.c_str(), "wbx");
#endif
        if (f == nullptr) {
            continue;  // a name taken; another one
        }
        bool ok = data.empty() || std::fwrite(data.data(), 1, data.size(), f) == data.size();
        ok = std::fclose(f) == 0 && ok;
        std::error_code ec;
        if (!ok) {
            fs::remove(staging, ec);
            return make_error(ErrorCode::IoError, "cannot write " + annokit::core::path_to_utf8(staging));
        }
        if (const std::error_code moved = move_in(staging, out, replace)) {
            fs::remove(staging, ec);
            return make_error(ErrorCode::IoError,
                              "cannot write " + annokit::core::path_to_utf8(out) + ": " + moved.message());
        }
        return annokit::core::Ok{};
    }
    return make_error(ErrorCode::IoError, "cannot create a file beside " + annokit::core::path_to_utf8(out));
}

}  // namespace o1602::tool

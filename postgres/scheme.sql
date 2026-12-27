CREATE TABLE IF NOT EXISTS files (
    file_id UUID PRIMARY KEY,
    name TEXT,

    size BIGINT NOT NULL CHECK (size >= 0),

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

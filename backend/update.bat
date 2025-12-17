yc serverless function version create ^
  --folder-id b1gtt2rcnf9dved031nm ^
  --function-name guestbook-back-1 ^
  --runtime python312 ^
  --entrypoint index.handler ^
  --memory 128m ^
  --execution-timeout 3s ^
  --source-path ./backend.zip ^
  --environment endpoint=grpcs://ydb.serverless.yandexcloud.net:2135 ^
  --environment database=/ru-central1/b1glr62hs447pmvpgln5/etnrp37f4hm2g64lf6r3 ^
  --environment backend=v1 ^
  --environment USE_METADATA_CREDENTIALS=1 ^
  --service-account-id aje5rqv14ck92gmjpbrb

yc serverless function version create ^
  --folder-id b1gtt2rcnf9dved031nm ^
  --function-name guestbook-back-2 ^
  --runtime python312 ^
  --entrypoint index.handler ^
  --memory 128m ^
  --execution-timeout 3s ^
  --source-path ./backend.zip ^
  --environment endpoint=grpcs://ydb.serverless.yandexcloud.net:2135 ^
  --environment database=/ru-central1/b1glr62hs447pmvpgln5/etnrp37f4hm2g64lf6r3 ^
  --environment backend=v2 ^
  --environment USE_METADATA_CREDENTIALS=1 ^
  --service-account-id aje5rqv14ck92gmjpbrb
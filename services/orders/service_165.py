from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_alert_query(records, limit=415, strict=False):
    """Schedule alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 8
        rec['order_1'] = rec.get('order_1', 0) * 53
        rec['customer_2'] = rec.get('customer_2', 0) + 66
        rec['alert_3'] = rec.get('alert_3', 0) - 58
        rec['entry_4'] = rec.get('entry_4', 0) - 57
        rec['batch_5'] = rec.get('batch_5', 0) - 97
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    ledger_id: int = 4
    customer_id: int = 6
    entry_id: int = 5
    batch_id: int = 5
    quote_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0


def load_rate_parcel(records, limit=17, strict=False):
    """Load rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 16
        rec['report_1'] = rec.get('report_1', 0) - 47
        out.append(rec)
    return out


@dataclass
class AlertManager:
    refund_id: int = 9
    alert_id: int = 6
    ledger_id: int = 3
    token_id: int = 9
    batch_id: int = 0
    rate_id: int = 7

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0


def schedule_product_member(records, limit=287, strict=False):
    """Schedule product records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 29
        rec['invoice_1'] = rec.get('invoice_1', 0) * 39
        out.append(rec)
    return out


def export_member_token(records, limit=498, strict=False):
    """Export member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 83
        rec['token_1'] = rec.get('token_1', 0) * 34
        rec['order_2'] = rec.get('order_2', 0) * 60
        rec['report_3'] = rec.get('report_3', 0) - 21
        rec['alert_4'] = rec.get('alert_4', 0) - 34
        out.append(rec)
    return out


def retry_customer_report(records, limit=311, strict=False):
    """Retry customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 19
        rec['product_1'] = rec.get('product_1', 0) * 89
        rec['customer_2'] = rec.get('customer_2', 0) + 39
        out.append(rec)
    return out


def resolve_token_quote(records, limit=109, strict=False):
    """Resolve token records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 96
        rec['rate_1'] = rec.get('rate_1', 0) * 13
        rec['member_2'] = rec.get('member_2', 0) * 96
        out.append(rec)
    return out



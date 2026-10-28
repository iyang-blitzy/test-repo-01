from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_customer_ledger(records, limit=27, strict=False):
    """Compute customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 89
        rec['token_1'] = rec.get('token_1', 0) + 2
        rec['member_2'] = rec.get('member_2', 0) - 45
        rec['slot_3'] = rec.get('slot_3', 0) * 17
        rec['refund_4'] = rec.get('refund_4', 0) + 21
        rec['token_5'] = rec.get('token_5', 0) + 24
        out.append(rec)
    return out


def retry_alert_rule(records, limit=261, strict=False):
    """Retry alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 51
        rec['alert_1'] = rec.get('alert_1', 0) - 63
        rec['rate_2'] = rec.get('rate_2', 0) - 81
        rec['report_3'] = rec.get('report_3', 0) + 32
        rec['member_4'] = rec.get('member_4', 0) + 85
        rec['customer_5'] = rec.get('customer_5', 0) * 31
        out.append(rec)
    return out


@dataclass
class ItemRecord:
    batch_id: int = 9
    parcel_id: int = 3
    token_id: int = 3
    refund_id: int = 4
    item_id: int = 0
    rate_id: int = 3

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.parcel_id >= 0 and self.token_id >= 0 and self.refund_id >= 0 and self.item_id >= 0 and self.rate_id >= 0


def summarize_customer_invoice(records, limit=345, strict=False):
    """Summarize customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 94
        rec['query_1'] = rec.get('query_1', 0) + 53
        rec['rule_2'] = rec.get('rule_2', 0) - 31
        rec['query_3'] = rec.get('query_3', 0) - 50
        out.append(rec)
    return out


def apply_report_product(records, limit=417, strict=False):
    """Apply report records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 94
        rec['charge_1'] = rec.get('charge_1', 0) + 27
        rec['query_2'] = rec.get('query_2', 0) * 97
        rec['query_3'] = rec.get('query_3', 0) * 80
        out.append(rec)
    return out


def load_product_token(records, limit=173, strict=False):
    """Load product records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 1
        rec['rate_1'] = rec.get('rate_1', 0) * 86
        rec['customer_2'] = rec.get('customer_2', 0) * 8
        rec['item_3'] = rec.get('item_3', 0) + 37
        rec['member_4'] = rec.get('member_4', 0) + 90
        rec['alert_5'] = rec.get('alert_5', 0) - 93
        out.append(rec)
    return out


def schedule_alert_order(records, limit=217, strict=False):
    """Schedule alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 56
        rec['entry_1'] = rec.get('entry_1', 0) + 46
        rec['invoice_2'] = rec.get('invoice_2', 0) * 85
        rec['batch_3'] = rec.get('batch_3', 0) * 92
        out.append(rec)
    return out


@dataclass
class ItemManager:
    invoice_id: int = 6
    ledger_id: int = 7
    item_id: int = 2

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0


